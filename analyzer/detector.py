from collections import defaultdict, Counter
from typing import Iterator, Dict, Any

from config import TARGET_KEYWORDS, ERROR_RATE_THRESHOLD

def analyze_logs(logs: Iterator[Dict[str, str]], target_level: str = None, target_keyword: str = None) -> Dict[str, Any]:
    """
    Analyzes log entries to count levels, detect keywords, find frequent errors,
    and bucket errors over time to compute stability status.
    """
    total_logs = 0
    errors_count = 0
    warnings_count = 0
    
    keyword_matches = []
    error_messages = Counter()
    
    # Store error counts per minute (e.g., "2023-10-27 10:30")
    error_distribution = defaultdict(int)
    
    for log in logs:
        # Filter logic
        if target_level and log["level"] != target_level:
            continue
            
        if target_keyword and target_keyword.lower() not in log["message"].lower():
            continue
            
        total_logs += 1
        level = log["level"]
        message = log["message"]
        
        if level == "WARNING":
            warnings_count += 1
        elif level == "ERROR":
            errors_count += 1
            error_messages[message] += 1
            
            # Bucketing errors by minute
            # Timestamp format like: 2026-04-08 10:30:15
            # Slice to remove seconds: "2026-04-08 10:30"
            minute_bucket = log["timestamp"][:16]
            error_distribution[minute_bucket] += 1
            
        # Global Keyword matching
        if any(kw in message.lower() for kw in TARGET_KEYWORDS):
            keyword_matches.append(log)
            
    # Compute most frequent error
    most_frequent_error = None
    if error_messages:
        most_frequent_error = error_messages.most_common(1)[0][0]
        
    # Determine system stability based on error rate
    is_unstable = False
    spikes = {}
    for minute, count in error_distribution.items():
        if count >= ERROR_RATE_THRESHOLD:
            is_unstable = True
            spikes[minute] = count
            
    return {
        "total_logs": total_logs,
        "errors": errors_count,
        "warnings": warnings_count,
        "most_frequent_error": most_frequent_error,
        "error_distribution": dict(error_distribution),
        "spikes": spikes,
        "is_unstable": is_unstable,
        "keyword_matches": len(keyword_matches)
    }
