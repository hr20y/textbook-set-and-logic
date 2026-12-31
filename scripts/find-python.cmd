@echo off
rem Called inside setlocal by the launchers. Pandoc also needs the interpreter path.
set "PYTHONUTF8=1"
if defined BOOK_PYTHON exit /b 0
for %%P in ("py -3" "python" "python3") do (
    if not defined BOOK_PYTHON for /f "delims=" %%E in ('%%~P -c "import sys,ssl,tarfile; sys.version_info >= (3,10) and print(sys.executable)" 2^>nul') do if exist "%%E" set "BOOK_PYTHON=%%E"
)
if not defined BOOK_PYTHON if exist "%USERPROFILE%\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe" set "BOOK_PYTHON=%USERPROFILE%\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe"
if not defined BOOK_PYTHON exit /b 1
exit /b 0
