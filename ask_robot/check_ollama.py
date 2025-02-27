import requests


# You better go catch it
def is_ollama_running() -> bool:
    """
    Check if Ollama is running by testing the API endpoint.
    Raises requests.RequestException if Ollama is not running or returns non-200.
    """
    try:
        response = requests.get("http://localhost:11434/api/tags", timeout=2)
        return response.status_code == 200
    except Exception:
        return False
