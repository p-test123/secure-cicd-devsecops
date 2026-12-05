# TEST FIXTURE - deliberately old base image
FROM python:3.10.4-slim

WORKDIR /app


RUN useradd -m appuser

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY app/ ./app/

USER appuser

EXPOSE 5000

CMD ["python", "app/app.py"]
