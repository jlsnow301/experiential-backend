# Start with Pytorch base image
FROM pytorch/pytorch:2.6.0-cuda12.6-cudnn9-runtime

# Install system dependencies
RUN apt-get update && apt-get install -y curl

# Set working directory
WORKDIR /app

# Copy application code
COPY . .

# Install Python dependencies, excluding torch-related packages
RUN sed -n '/^# Environment/,$p' requirements.txt > requirements_no_torch.txt && \
    pip3 install --no-cache-dir -r requirements_no_torch.txt

# Set environment variables
ENV NVIDIA_VISIBLE_DEVICES=all
ENV NVIDIA_DRIVER_CAPABILITIES=compute,utility

CMD ["python3", "-u", "app.py"]
