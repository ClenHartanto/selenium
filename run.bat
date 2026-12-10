@echo off
setlocal
pushd "%~dp0frontend"
if not exist node_modules (
    call npm install
    if errorlevel 1 goto failed
)
start "Hockey Frontend" cmd /k npm run dev
popd

pushd "%~dp0automation"
set "PYTHONPATH=%CD%\src"
python -m my_automation.cli
set "code=%errorlevel%"
popd
exit /b %code%

:failed
set "code=%errorlevel%"
popd
exit /b %code%
