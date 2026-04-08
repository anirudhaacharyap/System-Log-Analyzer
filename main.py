import sys
import argparse
from config import DEFAULT_LOG_FILE, DEFAULT_REPORT_FILE
from analyzer.parser import read_logs
from analyzer.detector import analyze_logs
from analyzer.summarizer import generate_report

def main():
    parser = argparse.ArgumentParser(description="Python-based Log Analyzer Tool for SRE workflows")
    parser.add_argument(
        "--file", 
        type=str, 
        default=DEFAULT_LOG_FILE,
        help="Path to the log file (default: logs/app.log)"
    )
    parser.add_argument(
        "--level", 
        type=str,
        choices=["INFO", "WARNING", "ERROR"],
        help="Filter logs by level"
    )
    parser.add_argument(
        "--keyword", 
        type=str,
        help="Filter logs by a specific keyword"
    )
    
    args = parser.parse_args()
    
    print(f"Analyzing {args.file}...")
    
    logs = read_logs(args.file)
    
    # Run detector
    metrics = analyze_logs(logs, target_level=args.level, target_keyword=args.keyword)
    
    if metrics["total_logs"] == 0:
        print("No logs found matching your criteria.")
        sys.exit(0)
        
    # Generate and print the report
    report = generate_report(metrics, output_file=DEFAULT_REPORT_FILE)
    print("\n" + report)
    print(f"\nReport successfully saved to {DEFAULT_REPORT_FILE}")

if __name__ == "__main__":
    main()
