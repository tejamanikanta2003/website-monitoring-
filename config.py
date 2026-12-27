# ─────────────────────────────────────────────
#  config.py  –  Uptime Monitor Settings
# ─────────────────────────────────────────────

# List of URLs to monitor
WEBSITES = [
    "https://www.google.com",
    "https://www.github.com",
    "https://www.example.com",
    # Add more URLs here ↓
    # "https://your-site.com",
]

# How often to check (in seconds). 300 = every 5 minutes
CHECK_INTERVAL = 300

# Timeout per request (seconds)
REQUEST_TIMEOUT = 10

# Log file path (created automatically)
LOG_FILE = "uptime.log"

# Desktop notifications: True or False
# Requires: pip install plyer
ENABLE_NOTIFICATIONS = True

# HTTP status codes that are considered "OK"
HEALTHY_CODES = {200, 201, 202, 204, 301, 302}
