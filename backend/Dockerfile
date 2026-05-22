FROM python:3.13-slim

WORKDIR /app

# uv
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

# Зависимости
COPY pyproject.toml uv.lock ./
RUN uv sync --frozen --no-dev

# Код
COPY . .

EXPOSE 8000

CMD ["uv", "run", "main.py"]
