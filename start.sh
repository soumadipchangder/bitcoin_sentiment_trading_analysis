#!/bin/bash
echo "🚀 Bitcoin Sentiment Analysis - Quick Start"
echo "=========================================="
pip install -r requirements.txt
python main.py
cd web
if command -v open >/dev/null 2>&1; then
    open http://localhost:8000
elif command -v xdg-open >/dev/null 2>&1; then
    xdg-open http://localhost:8000
fi
python -m http.server 8000
