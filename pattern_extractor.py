from pathlib import Path
from collections import Counter
import re

INPUT_FILE = Path("logs/sanitized_app.log")
REPORT_DIR = Path("reports")
REPORT_FILE = REPORT_DIR / "incident_summary.md"

IMPORTANT_LEVELS = ["ERROR", "CRITICAL", "WARNING"]

def normalize_log_line(line: str) -> str:
    """
    Remove timestamp and unstable fields so duplicate errors can be grouped.
    """
    line = re.sub(r"^\d{4}-\d{2}-\d{2}.*?\s(INFO|WARNING|ERROR|CRITICAL)\s", "", line)
    line = re.sub(r"request_id=\[REQUEST_ID\]", "request_id=[REQUEST_ID]", line)
    return line.strip()

def extract_patterns() -> Counter:
    if not INPUT_FILE.exists():
        raise FileNotFoundError(f"{INPUT_FILE} does not exist. Run sanitizer.py first.")

    counter = Counter()

    with open(INPUT_FILE, "r", encoding="utf-8") as file:
        for line in file:
            if any(level in line for level in IMPORTANT_LEVELS):
                normalized = normalize_log_line(line)
                counter[normalized] += 1

    return counter

def write_report(counter: Counter) -> None:
    REPORT_DIR.mkdir(exist_ok=True)

    total_events = sum(counter.values())
    top_patterns = counter.most_common(20)

    with open(REPORT_FILE, "w", encoding="utf-8") as report:
        report.write("# Incident Log Pattern Summary\n\n")
        report.write(f"Total important log events: {total_events}\n\n")
        report.write("## Top Log Patterns\n\n")

        for pattern, count in top_patterns:
            report.write(f"### Count: {count}\n")
            report.write("```text\n")
            report.write(pattern + "\n")
            report.write("```\n\n")

    print(f"Incident summary written to {REPORT_FILE}")

def main() -> None:
    patterns = extract_patterns()
    write_report(patterns)

    print("\nTop 5 patterns:\n")
    for pattern, count in patterns.most_common(5):
        print(f"{count}x - {pattern[:140]}")

if __name__ == "__main__":
    main()
