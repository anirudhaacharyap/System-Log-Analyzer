import os
from typing import Dict, Any

def generate_report(metrics: Dict[str, Any], output_file: str = None) -> str:
    """Generates a human-readable text report from the metrics."""
    lines = []
    lines.append("========= LOG ANALYSIS REPORT =========")
    lines.append(f"Total Logs: {metrics['total_logs']}")
    lines.append(f"Errors: {metrics['errors']}")
    lines.append(f"Warnings: {metrics['warnings']}")
    lines.append("")
    
    if metrics["is_unstable"]:
        lines.append("⚠️  High error rate detected")
        
    if metrics["most_frequent_error"]:
        lines.append(f"🔥 Most frequent issue: \"{metrics['most_frequent_error']}\"")
        
    lines.append("")
    lines.append("Error Distribution:")
    if not metrics["error_distribution"]:
        lines.append("  None")
    else:
        # Sort by chronological time string
        sorted_times = sorted(metrics["error_distribution"].items())
        for time_str, count in sorted_times:
            spike_marker = ""
            if time_str in metrics.get("spikes", {}):
                spike_marker = " ⚠️ SPIKE"
            lines.append(f"{time_str} -> {count} errors{spike_marker}")
            
    lines.append("")
    status = "UNSTABLE" if metrics["is_unstable"] else "STABLE"
    lines.append(f"# System Status: {status}")
    
    report_text = "\n".join(lines)
    
    # Save report
    if output_file:
        os.makedirs(os.path.dirname(os.path.abspath(output_file)), exist_ok=True)
        try:
            with open(output_file, "w", encoding="utf-8") as f:
                f.write(report_text)
        except Exception as e:
            print(f"Failed to write report to {output_file}: {e}")
            
    return report_text
