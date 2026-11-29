
import re
from pathlib import Path
from collections import Counter, defaultdict

SUMMARY_FILE = Path("reports/incident_summary.md")
OUTPUT_FILE = Path("reports/classified_incidents.md")

SERVICE_CATEGORIES = {
    "jenkins": "CI/CD / Jenkins",
    "kubernetes": "Kubernetes",
    "kubelet": "Kubernetes",
    "docker-runtime": "Container / Docker",
    "worker-node": "Infrastructure",
}

DATABASE_PATTERNS = [
    r"postgres",
    r"database connection",
    r"connection pool",
    r"max connections",
    r"\bsql\b",
]

MESSAGE_RULES = {
    "Kubernetes": [
        r"crashloopbackoff",
        r"oomkilled",
        r"imagepullbackoff",
        r"probe failed",
        r"\bpod\b",
        r"rollout",
    ],
    "Container / Docker": [
        r"docker",
        r"container failed",
        r"container terminated",
        r"image build",
        r"port is already allocated",
    ],
    "CI/CD / Jenkins": [
        r"jenkins",
        r"pipeline failed",
        r"deployment stage failed",
    ],
    "Infrastructure": [
        r"node memory pressure",
        r"cpu utilization",
        r"disk pressure",
        r"node not ready",
    ],
    "Application": [
        r"internal server error",
        r"returned 500",
        r"failed login",
        r"background worker",
        r"upstream timed out",
        r"cache miss",
        r"user session expired",
    ],
}


def classify_incident(pattern: str) -> str:
    text = pattern.lower()

    # 1. Identify the originating service first.
    service_match = re.search(r"\bservice=([^\s]+)", text)

    if service_match:
        service = service_match.group(1).lower()

        if service in SERVICE_CATEGORIES:
            return SERVICE_CATEGORIES[service]

    # 2. Check the actual error message.
    message_match = re.search(r"message=['\"](.*?)['\"]", text)
    message = message_match.group(1).lower() if message_match else text

    # 3. Identify database-related errors.
    if any(re.search(p, message) for p in DATABASE_PATTERNS):
        return "Database"

    # 4. Apply remaining message-based rules.
    for category, patterns in MESSAGE_RULES.items():
        if any(re.search(p, message) for p in patterns):
            return category

        # Identify normal operational events.
    NORMAL_PATTERNS = [
        r"health check passed",
        r"user session validated",
        r"background job completed",
        r"request processed successfully",
    ]

    if any(re.search(p, message) for p in NORMAL_PATTERNS):
        return "Normal"

    return "Unknown"


def main():
    if not SUMMARY_FILE.exists():
        raise FileNotFoundError(
            f"Missing {SUMMARY_FILE}. Run pattern_extractor.py first."
        )

    content = SUMMARY_FILE.read_text(encoding="utf-8")

    entries = re.findall(
        r"### Count:\s*(\d+)\s*```text\s*\n(.*?)\n```",
        content,
        flags=re.DOTALL,
    )

    category_patterns = defaultdict(list)
    category_events = Counter()

    for count_text, pattern in entries:
        count = int(count_text)
        category = classify_incident(pattern)

        category_patterns[category].append((count, pattern))
        category_events[category] += count

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with OUTPUT_FILE.open("w", encoding="utf-8") as f:
        f.write("# Classified Incident Report\n\n")
        f.write("## Incident Category Summary\n\n")

        for category, patterns in sorted(
            category_patterns.items(),
            key=lambda item: category_events[item[0]],
            reverse=True,
        ):
            f.write(
                f"- **{category}:** {len(patterns)} unique patterns, "
                f"{category_events[category]} log events\n"
            )

        f.write("\n## Classified Log Patterns\n\n")

        for category, patterns in category_patterns.items():
            f.write(f"## {category}\n\n")

            for count, pattern in sorted(
                patterns, key=lambda item: item[0], reverse=True
            ):
                f.write(f"### Occurrences: {count}\n")
                f.write(f"```text\n{pattern}\n```\n\n")

    print(f"Classified incident report written to {OUTPUT_FILE}")
    print("\nCategory summary:")

    for category, total in category_events.most_common():
        print(
            f"{category}: {len(category_patterns[category])} unique patterns, "
            f"{total} events"
        )


if __name__ == "__main__":
    main()
