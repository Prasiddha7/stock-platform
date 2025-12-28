# 1️⃣ Base image
FROM python:3.11-slim

# 2️⃣ Environment variables
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# 3️⃣ Set working directory
WORKDIR /app

# 4️⃣ Install system dependencies (Postgres + build tools)
RUN apt-get update && apt-get install -y \
    build-essential \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

# 5️⃣ Copy requirements first (Docker cache optimization)
COPY requirements.txt .

# 6️⃣ Install Python dependencies
RUN pip install --upgrade pip && pip install -r requirements.txt

# 7️⃣ Copy project code
COPY . .

# 8️⃣ Expose port
EXPOSE 8000

# 9️⃣ Default command (can be overridden by docker-compose)
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
