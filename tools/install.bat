@echo off
set PYTHONIOENCODING=utf-8
set FORCE_COLOR=1

REM Remove existing venv
if exist venv (
    echo Removing existing venv...
    deactivate
    rmdir /s /q venv
)

python -m venv venv
call venv\Scripts\activate.bat
pip install -r requirements.txt
