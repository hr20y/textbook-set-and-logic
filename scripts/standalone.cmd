@echo off
setlocal EnableExtensions DisableDelayedExpansion
title Quarto Standalone HTML
pushd "%~dp0.." || goto :badroot
if not exist "_quarto.yml" goto :badroot
set "cli="
for %%Q in (quarto.exe) do set "cli=%%~$PATH:Q"
if not defined cli if exist "%LOCALAPPDATA%\Apps\Quarto\bin\quarto.exe" set "cli=%LOCALAPPDATA%\Apps\Quarto\bin\quarto.exe"
if not defined cli if exist "%ProgramFiles%\Quarto\bin\quarto.exe" set "cli=%ProgramFiles%\Quarto\bin\quarto.exe"
if not defined cli (
    echo Quarto not found. Install Quarto from https://quarto.org/docs/get-started/
    goto :failed
)
set "PYTHONUTF8=1"
set "runner="
for %%P in ("py -3" "python" "python3") do (
    if not defined runner (
        %%~P -c "import sys, ssl, tarfile; sys.exit(sys.version_info < (3,10))" >nul 2>&1
        if not errorlevel 1 set "runner=%%~P"
    )
)
if not defined runner (
    echo Python 3.10 or newer is required. Install from https://www.python.org/downloads/ and enable PATH.
    goto :failed
)
set "opt=--open"
if /i "%~1"=="--no-open" set "opt="
%runner% -u "scripts\standalone.py" --quarto "%cli%" %opt%
if errorlevel 1 goto :failed
popd
exit /b 0

:badroot
echo Cannot find the book root. Keep standalone.cmd under scripts next to _quarto.yml.
:failed
pause
popd
exit /b 1
