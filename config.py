import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Default paths
DEFAULT_LOG_FILE = os.path.join(BASE_DIR, "logs", "app.log")
DEFAULT_REPORT_FILE = os.path.join(BASE_DIR, "reports", "report.txt")

# Keywords for detection
TARGET_KEYWORDS = ["timeout", "failed", "connection", "refused"]

# Time-based analysis thresholds
# If errors exceed this amount within a single grouped minute, flag as spike and unstable.
ERROR_RATE_THRESHOLD = 10
