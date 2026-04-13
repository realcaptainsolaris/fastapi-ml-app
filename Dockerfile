FROM python:3.13-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    UV_LINK_MODE=copy \
    UV_PYTHON_DOWNLOADS=never \
    UV_PROJECT_ENVIRONMENT=/opt/venv

# wichtig, muss von root sein!
ENV PATH="/opt/venv/bin:$PATH"

WORKDIR /app

RUN echo "========== DOCKERFILE UV installing .... =========="

# system deps für psycopg / postgres
RUN apt-get update && apt-get install -y \
    libpq-dev \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# uv binary
COPY --from=ghcr.io/astral-sh/uv:0.8.14 /uv /uvx /bin/

# dependency definition
COPY ./pyproject.toml ./uv.lock ./

# install deps
RUN --mount=type=cache,target=/root/.cache \
    uv sync --frozen --no-install-project

# app + model
COPY ./app ./app
COPY ./model ./model

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
