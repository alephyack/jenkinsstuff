FROM python:3.12-slim

WORKDIR /app

# Install dependencies first
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY main.py .

# Create and use a non-root user
RUN useradd --create-home appuser
USER appuser

# Run the Python application
CMD ["python", "main.py"]
