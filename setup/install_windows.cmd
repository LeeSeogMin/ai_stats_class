@echo off
rem Double-click this file inside the cloned ai_stats folder. It runs setup_windows.ps1 with the execution policy bypassed for this run only.
if not exist "%~dp0setup_windows.ps1" (
  echo setup_windows.ps1 is missing. Clone the course repository again (install guide, step 4), then run this file inside the cloned folder.
  pause
  exit /b 1
)
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0setup_windows.ps1"
pause
