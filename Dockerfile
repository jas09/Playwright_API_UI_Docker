FROM mcr.microsoft.com/playwright/python:v1.65.2-noble

WORKDIR /app

# Copy dependency definitions
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy automation project
COPY . .

# Default test execution
CMD ["pytest", "-v", "-s"]
