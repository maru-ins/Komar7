FROM python:3.11-slim

# Set working directory
WORKDIR /worker

# Copy requirements file
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy worker source code
COPY . .

# Set environment variables
ENV PYTHONUNBUFFERED=1

# Run worker
CMD ["python", "worker.py"]
