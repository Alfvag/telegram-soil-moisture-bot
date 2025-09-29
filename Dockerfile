FROM python:3.11-slim

# Install required system dependencies
RUN apt-get update && apt-get install -y \
    gnupg \
    wget \
    && rm -rf /var/lib/apt/lists/*

# Install matplotlib dependencies
RUN apt-get update && apt-get install -y \
    libfreetype6-dev \
    pkg-config \
    && rm -rf /var/lib/apt/lists/*

# Set up working directory
WORKDIR /app

# Copy requirements first to leverage Docker cache
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY app.py bot_helpers.py db_helpers.py .env ./

# Run the bot
CMD ["python", "app.py"]