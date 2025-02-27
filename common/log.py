from datetime import datetime

COLORS = {
    "green": "\033[92m",
    "yellow": "\033[93m",
    "red": "\033[91m",
    "blue": "\033[94m",
}
RESET = "\033[0m"


def current_time():
    """Returns the current time in the format HH:MM:SS"""
    return datetime.now().strftime("%H:%M:%S")


def log_error(message: str):
    """Logs an error message (red)"""
    print(f"{COLORS['red']}[Error]{RESET}@{current_time()} {message}", flush=True)


def log_warn(message: str):
    """Logs a warning message (yellow)"""
    print(f"{COLORS['yellow']}[Warn]{RESET}@{current_time()} {message}", flush=True)


def log_info(message: str):
    """Logs an info message (blue)"""
    print(f"{COLORS['blue']}[Info]{RESET}@{current_time()} {message}", flush=True)


def log_success(message: str):
    """Logs a success message (green)"""
    print(f"{COLORS['green']}[Success]{RESET}@{current_time()} {message}", flush=True)
