#!/bin/bash
if [ -d "venv" ]; then
    echo "Removing virtual environment..."
    deactivate
    rm -rf venv
    echo "Virtual environment removed successfully."
else
    echo "No virtual environment found."
fi