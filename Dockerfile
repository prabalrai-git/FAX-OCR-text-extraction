FROM python:3.11-slim

# Install system dependencies for Tesseract OCR
RUN apt-get update && apt-get install -y \
    tesseract-ocr \
    libtesseract-dev \
    poppler-utils \
    && rm -rf /var/lib/apt/lists/*

# Set workdir
WORKDIR /app

# Copy requirements and install Python packages
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy source code
COPY app ./app
COPY uploads ./uploads

# Create uploads folder if not exists
RUN mkdir -p uploads

# Expose FastAPI port
EXPOSE 4000

# Run the app
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "4000"]
