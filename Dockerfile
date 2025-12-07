# Use lightweight Python base image
FROM python:3.10-slim

# Create work directory inside container
WORKDIR /app

# Copy requirement list
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy project files
COPY . .

# Expose Flask port
EXPOSE 5000

# Run using gunicorn (production server)
CMD ["gunicorn", "-b", "0.0.0.0:5000", "app:app"]
