import shutil
import subprocess
from pathlib import Path

SUMMARY_FILE = Path("reports/incident_summary.md")
AI_REPORT_FILE = Path("reports/ai_investigation.md")

def build_prompt(summary: str) -> str:
    return f"""
You are a senior Site Reliability Engineer.

Analyze the following sanitized and aggregated production log summary.

Important rules:
- Do not assume facts that are not present.
- Do not invent services.
- Give a confidence score.
- Provide next investigation steps.
- Keep the response practical for a DevOps engineer.
- Clearly mention what a human engineer must verify.

Return the answer in this format:

1. Most Likely Root Cause
2. Evidence From Logs
3. Impacted Systems
4. Recommended Next Commands
5. Confidence Score
6. What Human Engineer Must Verify

Log Summary:

{summary}
"""

def ask_ollama(prompt: str) -> str:
    if shutil.which("ollama") is None:
        return """
Ollama is not installed or not available in PATH.

 install Ollama and run:

    ollama pull mistral

Then run this script again:

    python ai_investigator.py

Until then, this script cannot call the local model.
"""

    result = subprocess.run(
        ["ollama", "run", "mistral"],
        input=prompt,
        text=True,
        capture_output=True,
        check=False,
        encoding="utf-8",
        errors="replace",
    )

    if result.returncode != 0:
        return f"""
Ollama returned an error.

STDERR:
{result.stderr}

Try running:

    ollama pull mistral
    ollama run mistral
"""

    return result.stdout

def main() -> None:
    if not SUMMARY_FILE.exists():
        raise FileNotFoundError("Run pattern_extractor.py first.")

    summary = SUMMARY_FILE.read_text(encoding="utf-8")
    prompt = build_prompt(summary)

    print("Sending sanitized + aggregated summary to local AI model...")
    response = ask_ollama(prompt)

    AI_REPORT_FILE.write_text(response, encoding="utf-8")

    print(f"AI investigation report written to {AI_REPORT_FILE}")
    print("\n--- AI RESPONSE ---\n")
    print(response)

if __name__ == "__main__":
    main()
