FROM python:3.11-alpine

EXPOSE 8005

ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

WORKDIR /app

COPY . /app

ENV POETRY_VERSION=1.6.1
RUN pip install "poetry==$POETRY_VERSION"
RUN poetry install

CMD ["sh", "-c", "poetry run uvicorn src.main:app --port 8000 --host 0.0.0.0 --reload"]