@echo off
setlocal EnableExtensions DisableDelayedExpansion
call "%~dp0find-python.cmd"
if not defined BOOK_PYTHON (
    echo Python 3.10 or newer is required.
    exit /b 1
)
"%BOOK_PYTHON%" "%~dp0lookup.py" %*
exit /b %errorlevel%
