# 1. Official Lightweight Python Base Image
FROM python:3.10-slim

# 2. Prevent Python from writing .pyc files & enable unbuffered logs
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

# 3. Set working directory inside container
WORKDIR /app

# 4. Install system dependencies required for potential C-extensions
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    curl \
    && rm -rf /var/lib/apt/lists/*

# 5. Copy requirements.txt first (Leverages Docker Layer Caching)
COPY requirements.txt .

# 6. Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# 7. Copy application source code and configurations
COPY . .

# 8. Expose Streamlit default port
EXPOSE 8501

# 9. Healthcheck to verify app readiness
HEALTHCHECK CMD curl --fail http://localhost:8501/_stcore/health || exit 1

# 10. Command to launch Streamlit application
CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]