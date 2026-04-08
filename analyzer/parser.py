import re
from typing import Iterator, Dict, Optional

# Expected format: [2023-10-27 10:30:00] [ERROR] Timeout occurred
LOG_PATTERN = re.compile(
    r"^\[(?P<timestamp>\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2})\] \[(?P<level>[A-Z]+)\] (?P<message>.*)$"
)

def parse_line(line: str) -> Optional[Dict[str, str]]:
    """Parses a single log line."""
    match = LOG_PATTERN.match(line.strip())
    if match:
        return match.groupdict()
    return None

def read_logs(file_path: str) -> Iterator[Dict[str, str]]:
    """Generator that yields parsed log entries line by line."""
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            for line in f:
                if not line.strip():
                    continue
                parsed = parse_line(line)
                if parsed:
                    yield parsed
    except FileNotFoundError:
        print(f"Error: Log file not found at {file_path}")
        return
    except Exception as e:
        print(f"Error reading {file_path}: {e}")
        return
