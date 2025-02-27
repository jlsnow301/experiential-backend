import os
import subprocess
import sys
from typing import Callable, List, TypedDict

from common.log import log_error, log_info, log_success, log_warn


class Module(TypedDict):
    name: str
    args: List[str]
    should_run: Callable[[], bool]


def has_files(folder: str) -> bool:
    """Check if there are files in the folder"""
    return os.path.exists(folder) and os.listdir(folder) != []


modules_to_run: List[Module] = [
    {"name": "sec_tickers", "args": [], "should_run": lambda: True},
    {"name": "get_filings", "args": ["--prune"], "should_run": lambda: True},
    {
        "name": "md_converter",
        "args": ["--prune"],
        "should_run": lambda: has_files("processing"),
    },
    {"name": "start_ollama", "args": [], "should_run": lambda: has_files("data")},
    {"name": "ask_robot", "args": [], "should_run": lambda: has_files("data")},
]


def run_modules(modules: List[str | dict]) -> bool:
    """Run Python modules from subfolders"""
    log_info(f"Running {len(modules)} modules")

    for module in modules:
        if not module["should_run"]():
            log_warn(f"Ending early: {module['name']} did not meet run criteria")
            return

        name = module["name"]
        args = module["args"]

        cmd = [sys.executable, "-m", name] + args
        log_info(f"Running {name} {' '.join(args)}")

        # Run module with real-time output
        result = subprocess.run(cmd, text=True)

        if result.returncode != 0:
            raise Exception(f"Error running module {name}")

        log_success(f"Successfully ran module {name}")


if __name__ == "__main__":
    try:
        run_modules(modules_to_run)
    except Exception as e:
        log_error(f"An error occurred: {str(e)}")
        sys.exit(1)
