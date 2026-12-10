@echo off
setlocal
pushd "%~dp0"
set "PYTHONPATH=%CD%\src"
python -m my_automation.cli
set "code=%errorlevel%"
popd
exit /b %code%
