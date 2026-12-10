@echo off
setlocal
set "ROOT=%~dp0"
set "AUTOMATION=%ROOT%automation"
set "PYTHON=%AUTOMATION%\.venv\Scripts\python.exe"
set "DIST=%ROOT%dist"

pushd "%AUTOMATION%"
if errorlevel 1 goto failed

if not exist "%PYTHON%" (
    python -m venv .venv
    if errorlevel 1 goto failed
)

"%PYTHON%" -m pip install -r requirements.txt
if errorlevel 1 goto failed
"%PYTHON%" -m pip install pyinstaller
if errorlevel 1 goto failed

"%PYTHON%" -m PyInstaller --noconfirm --clean --onedir --console --name HockeyScraper --paths src --collect-all selenium --add-data "%AUTOMATION%\config:config" --add-data "%AUTOMATION%\template:template" --distpath "%DIST%" --workpath "%AUTOMATION%\build\work" --specpath "%AUTOMATION%\build\spec" src\my_automation\cli.py
if errorlevel 1 goto failed

xcopy "%AUTOMATION%\config" "%DIST%\HockeyScraper\config\" /E /I /Y >nul
if errorlevel 1 goto failed
xcopy "%AUTOMATION%\template" "%DIST%\HockeyScraper\template\" /E /I /Y >nul
if errorlevel 1 goto failed

popd
echo.
echo Build complete: %DIST%\HockeyScraper\HockeyScraper.exe
pause
exit /b 0

:failed
set "BUILD_ERROR=%ERRORLEVEL%"
if "%BUILD_ERROR%"=="0" set "BUILD_ERROR=1"
popd
echo.
echo Build failed with exit code %BUILD_ERROR%.
pause
exit /b %BUILD_ERROR%

