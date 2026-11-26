# ==========================================
# STAGE 1: BUILDER
# ==========================================

FROM python:3.12-slim-bookworm AS builder

WORKDIR /build

# Create isolated Python environment
RUN python -m venv /opt/venv

ENV PATH="/opt/venv/bin:$PATH"

# Install application dependencies
COPY requirements.txt .

RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt && \
    pip check


# ==========================================
# STAGE 2: RUNTIME
# ==========================================

FROM python:3.12-slim-bookworm AS runtime

ENV VIRTUAL_ENV=/opt/venv
ENV PATH="/opt/venv/bin:$PATH"
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

# Create non-root application user
RUN groupadd --system --gid 10001 app && \
    useradd --system --uid 10001 \
    --gid app --home-dir /app --no-create-home app && \
    mkdir -p /app/instance && \
    chown -R app:app /app

# Copy installed dependencies from builder
COPY --from=builder /opt/venv /opt/venv

# Copy application source code
COPY --chown=app:app app/ ./app/
COPY --chown=app:app config.py run.py init_db.py ./

# Run without root privileges
USER app

# Application port
EXPOSE 5000

# Container health check
HEALTHCHECK --interval=30s \
    --timeout=5s \
    --start-period=15s \
    --retries=3 \
    CMD ["python", "-c", "import urllib.request; urllib.request.urlopen('http://127.0.0.1:5000/health', timeout=3)"]

# Initialize database and start Gunicorn
CMD ["sh", "-c", "python init_db.py && exec gunicorn --bind 0.0.0.0:5000 --workers 2 --threads 4 --timeout 30 run:app"]

