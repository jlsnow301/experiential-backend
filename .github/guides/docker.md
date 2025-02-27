# Running with docker

## Prerequisites

- Docker installed
- Docker running
- A powerful nvidia gpu

## Installation

```bash
docker build -t my-app .
```

## Running

```bash
docker run -d --gpus all my-app
```
