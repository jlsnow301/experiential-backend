@echo off
if exist venv (
    echo Removing virtual environment...
    deactivate
    rmdir /s /q venv
    echo Virtual environment removed successfully.
) else (
    echo No virtual environment found.
)
