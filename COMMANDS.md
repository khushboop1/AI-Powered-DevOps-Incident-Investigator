# 

Use this file as your cheat sheet.

## 0. Open project

```bash
cd safe-ai-log-investigator
```

## 1. Show project structure

Linux/macOS/Git Bash:

```bash
find . -maxdepth 2 -type f
```

## 2. Generate fake production logs

```bash
python3 generate_logs.py
```

## 3. Show log volume

```bash
wc -l logs/raw_app.log
```


## 4. Show raw logs contain sensitive data

```bash
head -5 logs/raw_app.log
```


## 5. Show common manual investigation

```bash
grep ERROR logs/raw_app.log | head
```

```bash
grep CRITICAL logs/raw_app.log | head
```

## 6. Run sanitizer

```bash
python3 sanitizer.py
```

## 7. Compare raw and sanitized logs

```bash
head -3 logs/raw_app.log
```

```bash
head -3 logs/sanitized_app.log
```


## 8. Extract patterns

```bash
python3 pattern_extractor.py
```

## 9. Show generated incident summary

```bash
cat reports/incident_summary.md
```


## 10. Show token reduction

```bash
python3 token_estimator.py
```

## 11. Optional: prepare local AI model

```bash
ollama pull mistral
```

```bash
ollama run mistral
```

Exit Ollama chat after testing:

```text
/bye
```

## 12. Run AI investigator

```bash
python3 ai_investigator.py
```

## 13. Show AI report

```bash
cat reports/ai_investigation.md
```


## 14. Human validation commands

```bash
grep "PostgreSQL max connections reached" logs/sanitized_app.log | head
```

```bash
grep "Connection pool exhausted" logs/sanitized_app.log | head
```

```bash
grep "Database connection timeout" logs/sanitized_app.log | head
```

## 15. Clean generated files if you want to re-record

Linux/macOS/Git Bash:

```bash
rm -f logs/*.log reports/*.md
```


Then rerun:

```bash
python generate_logs.py
python sanitizer.py
python pattern_extractor.py
python token_estimator.py
python ai_investigator.py
```
