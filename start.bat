@echo off
echo 🚀 Bitcoin Sentiment Analysis - Quick Start
echo ==========================================
pip install -r requirements.txt
python main.py
cd web
start http://localhost:8000
python -m http.server 8000
pause
