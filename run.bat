@echo off
setlocal
pushd "%~dp0"

python -m pip install -r requirements.txt
if errorlevel 1 goto failed

python main.py
if errorlevel 1 goto failed

popd
exit /b 0

:failed
set "code=%errorlevel%"
popd
exit /b %code%
