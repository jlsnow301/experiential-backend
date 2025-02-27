import subprocess
import sys
import time

from common.contants import env


def setup_ollama():
    """Install and initialize Ollama with the env var model."""
    model = env["MODEL"]

    print("Installing Ollama")
    install_cmd = "curl -fsSL https://ollama.com/install.sh | sh"
    subprocess.run(install_cmd, shell=True, check=True)

    # Start Ollama server in background and wait
    subprocess.Popen("ollama serve", shell=True)
    time.sleep(10)  # Wait for server to start

    print("Pulling model")
    pull_cmd = f"ollama pull {model}"
    subprocess.run(pull_cmd, shell=True, check=True)


if __name__ == "__main__":
    try:
        setup_ollama()
    except Exception as e:
        print(f"Error during Ollama setup: {e}")
        sys.exit(1)
