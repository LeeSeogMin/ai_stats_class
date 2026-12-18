@echo off
rem Double-click this file inside the cloned ai_stats folder. It runs setup_windows.ps1 with the execution policy bypassed for this run only.
rem Do not wrap the message below in an if ( ... ) block: a ')' inside an echo line would close the block and cmd would exit with a syntax error.
if exist "%~dp0setup_windows.ps1" goto run
echo setup_windows.ps1 is missing. Clone the course repository again (install guide, step 4), then run this file inside the cloned folder.
pause
exit /b 1

:run
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0setup_windows.ps1"
pause
