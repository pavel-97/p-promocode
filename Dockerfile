FROM python:3.12-alpine3.20

EXPOSE 8005

ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

WORKDIR /app

COPY . /app

ENV POETRY_VERSION=1.8.2
RUN pip install "poetry==$POETRY_VERSION"
RUN poetry install

CMD ["sh", "-c", "poetry run uvicorn src.main:app --port 8000 --host 0.0.0.0 --reload"]