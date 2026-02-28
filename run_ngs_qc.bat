@echo off
cd /d C:\Users\Dell\OneDrive\Desktop\2026\ngs_qc_pipeline

call venv\Scripts\activate

start "" streamlit run app.py

timeout /t 5 >nul

start http://localhost:8501

exit