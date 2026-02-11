@echo off
cd /d "%~dp0"
python firebird_to_gsheet.py
if %errorlevel% neq 0 (
    echo Script failed at %date% %time% >> sync_errors.log
    exit /b %errorlevel%
)
echo Sync completed successfully at %date% %time% >> sync_log.txt
