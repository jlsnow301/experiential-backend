# Start with Pytorch base image
FROM python:3.11.11-slim

# Set working directory
WORKDIR /app

# Copy application code
COPY . .

# Install Python dependencies
RUN pip3 install --no-cache-dir -r requirements.txt

CMD ["python3", "-u", "app.py"]
