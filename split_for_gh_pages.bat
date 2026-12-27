@echo off
setlocal
if "%~1"=="" (
  echo Drag and drop an .iso, .img, or .bin file onto this .bat file.
  pause
  exit /b 1
)
where py >nul 2>nul
if %errorlevel%==0 (
  py "%~dp0split_for_gh_pages.py" "%~1"
) else (
  python "%~dp0split_for_gh_pages.py" "%~1"
)
pause
