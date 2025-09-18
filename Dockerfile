# Use a lightweight Python image for ARM
FROM python:3.12-slim

# Install system dependencies
RUN apt-get update && apt-get install -y \
    build-essential \
    python3-dev \
    && rm -rf /var/lib/apt/lists/*

# Set working directory
WORKDIR /app

# Install Python dependencies (RPi.GPIO + requests)
RUN pip install --no-cache-dir RPi.GPIO python-dotenv requests

# Copy app code
COPY doorbell_webhook.py /app/

# Run the script
CMD ["python3", "-u", "doorbell_webhook.py"]
