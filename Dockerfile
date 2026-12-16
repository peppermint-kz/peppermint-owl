FROM python:3.15-slim as builder
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1 \
    PYTHONPATH=/app

RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc \
    libxml2-dev \
    libxslt1-dev \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app
COPY requirements.txt .
RUN pip wheel --no-cache-dir --wheel-dir /wheels -r requirements.txt


FROM python:3.15-slim
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1

RUN apt-get update && apt-get install -y --no-install-recommends \
    tzdata \
    libxml2 \
    libxslt1.1 \
    libpq5 \
    librdkafka1 \
    && ln -snf /usr/share/zoneinfo/Asia/Almaty /etc/localtime \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app
COPY --from=builder /wheels /wheels
RUN pip install --no-cache-dir /wheels/* && rm -rf /wheels

COPY .env /.env
COPY app/ .

RUN useradd -m -u 1000 owl && \
    chown -R owl:owl /app

USER owl
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]