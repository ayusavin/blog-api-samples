FROM python:3.11.13-alpine3.21

WORKDIR /app

RUN apk add --no-cache curl

RUN pip install poetry==1.8.2

COPY pyproject.toml poetry.lock ./

RUN poetry install

COPY blog ./blog

CMD ["poetry", "run", "python", "-m", "blog.main"]
