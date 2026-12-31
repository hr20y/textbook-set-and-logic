@echo off
setlocal EnableExtensions DisableDelayedExpansion
title Quarto Preview

pushd "%~dp0.." || exit /b 1
if not exist "_quarto.yml" (
    echo Please put preview.cmd in the scripts folder next to the book's _quarto.yml.
    goto :failed
)

for %%Q in (quarto.exe) do set "cli=%%~$PATH:Q"
if not defined cli if exist "%LOCALAPPDATA%\Apps\Quarto\bin\quarto.exe" set "cli=%LOCALAPPDATA%\Apps\Quarto\bin\quarto.exe"
if not defined cli if exist "%ProgramFiles%\Quarto\bin\quarto.exe" set "cli=%ProgramFiles%\Quarto\bin\quarto.exe"
if not defined cli (
    echo Quarto not found. Please install it from https://quarto.org/docs/get-started/
    goto :failed
)

rem Keep the usual URL when possible. Quarto can select a free port otherwise.
set "portOpt="
"%SystemRoot%\System32\WindowsPowerShell\v1.0\powershell.exe" -NoProfile -NonInteractive -Command "exit [int]([Net.NetworkInformation.IPGlobalProperties]::GetIPGlobalProperties().GetActiveTcpListeners().Port -contains 4200)"
if not errorlevel 1 set "portOpt=--port 4200"
set "browserOpt="
if /i "%~1"=="--no-browser" set "browserOpt=--no-browser"

rem Python is needed only for chapters containing cross-book references.
call "%~dp0find-python.cmd"
echo Starting Quarto Preview. Close this window to stop.
echo.
"%cli%" preview --host 127.0.0.1 %portOpt% --render html %browserOpt% --lua-filter="%~dp0xref.lua"
if errorlevel 1 goto :failed
popd
exit /b 0

:failed
popd
pause
exit /b 1
