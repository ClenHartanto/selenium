@echo off
set "PYTHONPATH=%~dp0..\src"
call "%~dp0..\.venv\Scripts\activate.bat"
python -m my_automation.cli
