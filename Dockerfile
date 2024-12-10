FROM python:3.11-alpine

EXPOSE 8005

ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

WORKDIR /app

COPY . /app
COPY requirements.txt /app/requirements.txt

RUN pip install -r /app/requirements.txt
CMD ["sh", "-c", "uvicorn src.main:app --port 8000 --host 0.0.0.0 --reload"]
