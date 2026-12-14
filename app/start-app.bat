@echo off
REM Startet die Olympia-App im Browser (http://localhost:8501)
cd /d "%~dp0.."
python -m streamlit run app/app.py --theme.base light
