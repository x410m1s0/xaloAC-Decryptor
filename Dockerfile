FROM python:3.12-slim

WORKDIR /app

RUN apt-get update && apt-get install -y --no-install-recommends \
    chromium \
    && rm -rf /var/lib/apt/lists/*

COPY pyproject.toml uv.lock ./
RUN pip install uv && uv sync --no-dev

COPY src/ src/
COPY config.yaml .

EXPOSE 8000

CMD ["uv", "run", "xaloac-api"]