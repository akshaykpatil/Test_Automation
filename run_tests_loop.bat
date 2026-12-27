@echo off
setlocal EnableExtensions

cd /d "%~dp0" || exit /b 1

set "HEADLESS=false"
set "INTERVAL=5"
set "MAX_RUNS=2"

:parse_args
if "%~1"=="" goto args_done
if /I "%~1"=="--headed" goto set_headed
if /I "%~1"=="--headless" goto set_headless
if /I "%~1"=="--once" goto set_once
if /I "%~1"=="--help" goto usage
if /I "%~1"=="--interval" goto set_interval
if /I "%~1"=="--max-runs" goto set_max_runs
goto usage_error

:set_headed
set "HEADLESS=false"
goto next_arg

:set_headless
set "HEADLESS=true"
goto next_arg

:set_once
set "MAX_RUNS=1"
goto next_arg

:set_interval
if "%~2"=="" goto usage_error
set "INTERVAL=%~2"
shift
goto next_arg

:set_max_runs
if "%~2"=="" goto usage_error
set "MAX_RUNS=%~2"
shift
goto next_arg

:next_arg
shift
goto parse_args

:args_done
powershell -NoProfile -Command "if ($env:INTERVAL -notmatch '^(0|[1-9][0-9]{0,5})$' -or $env:MAX_RUNS -notmatch '^(0|[1-9][0-9]{0,5})$') { exit 1 }"
if errorlevel 1 goto usage_error

if not exist "test-results" mkdir "test-results"

if exist ".venv\Scripts\python.exe" (
    set "PYTHON=.venv\Scripts\python.exe"
) else (
    set "PYTHON=python"
)

set /a RUN_NUMBER=0

:run
set "RUN_ID="
for /f %%I in ('powershell -NoProfile -Command "Get-Date -Format yyyyMMdd_HHmmss_fff"') do set "RUN_ID=%%I"
if not defined RUN_ID (
    echo ERROR: Could not generate a timestamp for this test run.
    exit /b 1
)
set /a RUN_NUMBER+=1
set "REPORT=test-results\pytest-report-%RUN_ID%-%RUN_NUMBER%.html"
set "LOG=test-results\pytest-log-%RUN_ID%-%RUN_NUMBER%.txt"

echo.
echo [%date% %time%] Starting test run %RUN_NUMBER%
echo HEADLESS: %HEADLESS%
echo Report: %REPORT%
echo Log:    %LOG%

"%PYTHON%" -m pytest ".\tests" --html="%REPORT%" --self-contained-html > "%LOG%" 2>&1
set "TEST_EXIT_CODE=%ERRORLEVEL%"

>>"%LOG%" echo.
>>"%LOG%" echo Pytest exit code: %TEST_EXIT_CODE%
echo [%date% %time%] Run %RUN_NUMBER% finished with exit code %TEST_EXIT_CODE%.

if not "%MAX_RUNS%"=="0" if %RUN_NUMBER% GEQ %MAX_RUNS% exit /b %TEST_EXIT_CODE%

echo Waiting %INTERVAL% seconds before the next run. Close this window to stop.
powershell -NoProfile -Command "Start-Sleep -Seconds ([int]$env:INTERVAL)"
goto run

:usage_error
echo Invalid arguments.
goto usage_text
:usage
call :usage_text
exit /b 0
:usage_text
echo Usage: run_tests_loop.bat [--headed ^| --headless] [--interval SECONDS] [--max-runs COUNT ^| --once]
echo Defaults: headed, 5 seconds, 2 runs. COUNT 0 means unlimited.
exit /b 1
