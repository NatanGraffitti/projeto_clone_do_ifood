@echo off
echo === Iniciando servidor FastAPI ===
cd /d "%~dp0"
call venv\Scripts\activate
uvicorn main:app --reload
pause