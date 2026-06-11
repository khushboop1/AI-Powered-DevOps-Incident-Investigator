#!/usr/bin/env bash
set -e

echo "Step 1: Generate fake production logs"
python generate_logs.py

echo ""
echo "Step 2: Show raw log volume"
wc -l logs/raw_app.log
head -3 logs/raw_app.log

echo ""
echo "Step 3: Sanitize logs"
python sanitizer.py

echo ""
echo "Step 4: Compare raw vs sanitized"
echo "RAW:"
head -2 logs/raw_app.log
echo ""
echo "SANITIZED:"
head -2 logs/sanitized_app.log

echo ""
echo "Step 5: Extract repeated log patterns"
python pattern_extractor.py

echo ""
echo "Step 6: Estimate token reduction"
python token_estimator.py

echo ""
echo "Step 7: Run AI investigator"
python ai_investigator.py
