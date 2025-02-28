# Ai Backend

## Overview

This is a suite of applications that handle processing SEC filings for insights. The LLMs are local, you will need a powerful computer to run it.

## Features

- Gets sec tickers from SEC EDGAR, storing them in the db.
- Gets the raw 10-K filings for all tickers in the db, storing them for processing.
- Processes the raw 10-K filings into human-readable markdown files.
- Runs a local LLM to get predefined insights from the processed filings.
- Stores the responses in the db.

## Getting Started

### Prerequisites

- Git
- Python 3.10+
- The environment variables from a team member.

To run the LLM locally you will need:
- [Ollama installed](https://www.ollama.com/download)
- For fast processing, a good NVIDIA GPU is recommended.

### Installation

1. Clone the repository:

```bash
git clone https://github.com/jlsnow301/experiential-backend
cd experiential-backend
```

2. Run the setup script:

Windows:

```bash
.\tools\install.bat
```

\*nix:

```bash
.\tools\install.sh
```

## Guides

- [Contributing](.github/guides/contributing.md)
- [Architecture](.github/guides/architecture.md)
- [Docker](.github/guides/docker.md)
- [Usage](.github/guides/usage.md)
