@echo off
powershell -NoProfile -Command "Get-CimInstance Win32_Process -Filter \"Name='pythonw.exe'\" | Where-Object { $_.CommandLine -like '*Checking_Weather.py*' } | ForEach-Object { Stop-Process -Id $_.ProcessId -Force }"
del "%~dp0wallpaper.lock" >nul 2>&1
echo Weather Wallpaper stopped.
pause
