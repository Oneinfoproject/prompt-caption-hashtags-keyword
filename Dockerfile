# Base image
FROM python:3.10-slim



# Set working directory
WORKDIR /app


# Install OS-level dependencies
RUN apt-get update && apt-get install -y \
    ffmpeg \
    libsm6 \
    libxext6 \
    curl \
    && rm -rf /var/lib/apt/lists/*



# Install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt



# Copy the FastAPI app code
COPY . .



# Expose the FastAPI port
EXPOSE 8080



# Run the app
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8080"]

