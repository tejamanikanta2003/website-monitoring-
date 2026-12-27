"""
╔══════════════════════════════════════════════╗
║        Website Uptime Monitor v1.0           ║
║  Pings URLs on an interval, logs & alerts    ║
╚══════════════════════════════════════════════╝

Run:   python monitor.py
Stop:  Ctrl + C
Logs:  uptime.log  (auto-created next to this file)
"""

import requests
import time
import logging
import sys
from datetime import datetime
from config import (
    WEBSITES,
    CHECK_INTERVAL,
    REQUEST_TIMEOUT,
    LOG_FILE,
    ENABLE_NOTIFICATIONS,
    HEALTHY_CODES,
)

# ── Logging setup ────────────────────────────────────────────────────────────

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s  %(levelname)-8s  %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    handlers=[
        logging.FileHandler(LOG_FILE, encoding="utf-8"),   # → file
        logging.StreamHandler(sys.stdout),                 # → terminal
    ],
)
log = logging.getLogger("uptime")


# ── Desktop notification helper ───────────────────────────────────────────────

def send_notification(title: str, message: str) -> None:
    """Send a desktop notification (requires `plyer`).  Fails silently."""
    if not ENABLE_NOTIFICATIONS:
        return
    try:
        from plyer import notification
        notification.notify(
            title=title,
            message=message,
            app_name="Uptime Monitor",
            timeout=8,          # seconds the popup stays
        )
    except ImportError:
        log.warning("plyer not installed – desktop notifications disabled. "
                    "Run:  pip install plyer")
    except Exception as exc:
        log.debug(f"Notification failed: {exc}")


# ── Core check ───────────────────────────────────────────────────────────────

def check_website(url: str) -> dict:
    """
    Ping *url* and return a result dict:
        { url, status_code, response_time_ms, ok, error }
    """
    result = {"url": url, "status_code": None,
              "response_time_ms": None, "ok": False, "error": None}
    try:
        start = time.perf_counter()
        resp = requests.get(url, timeout=REQUEST_TIMEOUT,
                            headers={"User-Agent": "UptimeMonitor/1.0"})
        elapsed_ms = round((time.perf_counter() - start) * 1000)

        result["status_code"] = resp.status_code
        result["response_time_ms"] = elapsed_ms
        result["ok"] = resp.status_code in HEALTHY_CODES

    except requests.exceptions.ConnectionError:
        result["error"] = "Connection refused / DNS failure"
    except requests.exceptions.Timeout:
        result["error"] = f"Timed out after {REQUEST_TIMEOUT}s"
    except requests.exceptions.RequestException as exc:
        result["error"] = str(exc)

    return result


# ── One monitoring round ──────────────────────────────────────────────────────

def run_checks() -> None:
    """Check every URL once and log / notify on problems."""
    log.info("━" * 55)
    log.info(f"Running checks on {len(WEBSITES)} URL(s) …")

    for url in WEBSITES:
        r = check_website(url)

        if r["ok"]:
            log.info(
                f"✅  UP    {url}  "
                f"[{r['status_code']}]  {r['response_time_ms']} ms"
            )
        else:
            # Build a human-readable reason
            if r["error"]:
                reason = r["error"]
                code_str = "N/A"
            else:
                reason = f"Unexpected HTTP {r['status_code']}"
                code_str = str(r['status_code'])

            log.error(
                f"🔴  DOWN  {url}  "
                f"[{code_str}]  Reason: {reason}"
            )

            # Desktop alert
            send_notification(
                title=f"🔴 Site DOWN: {url}",
                message=f"Status: {code_str}\nReason: {reason}\n"
                        f"Time: {datetime.now().strftime('%H:%M:%S')}",
            )


# ── Entry point ───────────────────────────────────────────────────────────────

def main() -> None:
    print("""
  ╔══════════════════════════════════════════╗
  ║      Website Uptime Monitor — START      ║
  ╚══════════════════════════════════════════╝
""")
    log.info(f"Monitor started  |  interval = {CHECK_INTERVAL}s  |  "
             f"log = {LOG_FILE}")
    log.info(f"Watching {len(WEBSITES)} site(s): " + ", ".join(WEBSITES))

    try:
        while True:
            run_checks()
            log.info(f"⏳  Next check in {CHECK_INTERVAL // 60} min "
                     f"{CHECK_INTERVAL % 60}s …\n")
            time.sleep(CHECK_INTERVAL)

    except KeyboardInterrupt:
        log.info("Monitor stopped by user (Ctrl+C). Goodbye!")
        print("\n  Monitor stopped. Check uptime.log for history.\n")


if __name__ == "__main__":
    main()
