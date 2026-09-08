FROM python:3.12-slim

# Log'lar darrov ko'rinishi uchun
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1

WORKDIR /app

# Avval faqat requirements — Docker cache samarasi uchun
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# So'ng kod
COPY . .

CMD ["python", "bot.py"]
