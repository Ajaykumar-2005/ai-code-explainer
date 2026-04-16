@echo off
cd /d "%~dp0"
title AI Code Explainer
echo Starting AI Code Explainer...
python -m streamlit run app.py
pause