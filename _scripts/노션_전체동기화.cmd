@echo off
cd /d "%~dp0.."
"C:\Users\ryan\AppData\Local\Programs\Python\Python312\python.exe" _scripts\notion_sync.py sync --all
pause
