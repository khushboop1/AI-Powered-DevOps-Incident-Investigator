import re
from pathlib import Path

INPUT_FILE = Path("logs/raw_app.log")
OUTPUT_FILE = Path("logs/sanitized_app.log")

PATTERNS = {
    "EMAIL": r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+",
    "IP": r"\b(?:\d{1,3}\.){3}\d{1,3}\b",
    "TOKEN": r"(sk_live_[a-zA-Z0-9_]+|ghp_[a-zA-Z0-9]+|api-token-[a-zA-Z0-9-]+|Bearer\s+[a-zA-Z0-9._-]+)",
    "REQUEST_ID": r"req-\d+",
    "INTERNAL_HOST": r"\b[a-zA-Z0-9-]+\.internal\.local\b",
}

def sanitize_line(line: str) -> str:
    sanitized = line
    for label, pattern in PATTERNS.items():
        sanitized = re.sub(pattern, f"[{label}]", sanitized)
    return sanitized

def sanitize_file() -> None:
    if not INPUT_FILE.exists():
        raise FileNotFoundError(f"{INPUT_FILE} does not exist. Run generate_logs.py first.")

    OUTPUT_FILE.parent.mkdir(exist_ok=True)

    with open(INPUT_FILE, "r", encoding="utf-8") as infile, open(
        OUTPUT_FILE, "w", encoding="utf-8"
    ) as outfile:
        for line in infile:
            outfile.write(sanitize_line(line))

    print(f"Sanitized log written to {OUTPUT_FILE}")

if __name__ == "__main__":
    sanitize_file()
