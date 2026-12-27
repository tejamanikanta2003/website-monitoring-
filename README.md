
# WebUP — Website Uptime Monitor

A lightweight Python Website Uptime Monitor that periodically pings target URLs, tracks HTTP status codes and response times (in milliseconds), logs check history to a file, and sends instant desktop alerts when a site goes down.

---

## Features

- **Automated Interval Checks:** Pings a configurable list of websites at regular intervals (default: every 5 minutes).
- **Response Time & Status Tracking:** Records exact latency (`ms`) and validates responses against healthy HTTP status codes (`200`, `201`, `202`, `204`, `301`, `302`).
- **Dual Logging:** Outputs clean, timestamped status logs to both the terminal and `uptime.log`.
- **Instant Desktop Notifications:** Uses `plyer` to trigger native OS pop-up alerts whenever a site returns an unexpected status code, times out, or fails to connect.
- **Simple Configuration:** Manage URLs, check intervals, timeouts, and notification preferences in a single `config.py` file.

---

## Project Structure

```text
WebUP/
├── monitor.py          # Main monitoring loop, HTTP checks, logging, and alerts
├── config.py           # User settings (URLs, check interval, timeout, healthy codes)
├── requirements.txt    # Python dependencies
└── uptime.log          # Auto-generated log file storing historical check results
```

---

## Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com<your-username>/WebUP.git
   cd WebUP
   ```

2. **Install the required dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

---

## Configuration

Open `config.py` to customize your monitoring preferences:

```python
# List of URLs to monitor
WEBSITES = [
    "https://google.com",
    "https://github.com",
    "https://example.com",
]

# How often to check (in seconds). 300 = every 5 minutes
CHECK_INTERVAL = 300

# Timeout per request (seconds)
REQUEST_TIMEOUT = 10

# Log file path (created automatically)
LOG_FILE = "uptime.log"

# Desktop notifications: True or False
ENABLE_NOTIFICATIONS = True

# HTTP status codes that are considered "OK"
HEALTHY_CODES = {200, 201, 202, 204, 301, 302}
```

---

## Usage

Run the monitor from your terminal:

```bash
python monitor.py
```

Press `Ctrl + C` at any time to stop the monitor gracefully.

### Sample Log Output (`uptime.log`)

```text
2026-04-28 10:24:37  INFO      Monitor started  |  interval = 300s  |  log = uptime.log
2026-04-28 10:24:37  INFO      Watching 3 site(s): https://google.com, https://github.com, https://example.com
2026-04-28 10:24:37  INFO      ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
2026-04-28 10:24:37  INFO      Running checks on 3 URL(s) …
2026-04-28 10:24:39  INFO      ✅  UP    https://google.com  [200]  2090 ms
2026-04-28 10:24:43  INFO      ✅  UP    https://github.com  [200]  3542 ms
2026-04-28 10:24:44  INFO      ✅  UP    https://example.com  [200]  1421 ms
2026-04-28 10:24:44  INFO      ⏳  Next check in 5 min 0s …
```

When an outage occurs:

```text
2026-04-28 11:49:56  ERROR     🔴  DOWN  https://google.com  [N/A]  Reason: Connection refused / DNS failure
```

---

## Requirements

- Python 3.7+
- `requests>=2.31.0`
- `plyer>=2.1.0` (for desktop notifications)
