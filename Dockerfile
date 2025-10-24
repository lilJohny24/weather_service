FROM python:3.12-slim

WORKDIR /online_shop

COPY requirements.txt .
COPY bot/ ./bot/

RUN pip install --no-cache-dir -r requirements.txt && pip install pytest pytest-asyncio
RUN mkdir -p /app/logs

COPY . .

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]

