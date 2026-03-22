# ─────────────────────────────────────────────────────────────────
# Stage 1: Builder — install dependencies in an isolated layer
# ─────────────────────────────────────────────────────────────────
FROM python:3.11-slim AS builder

WORKDIR /build

# Copy only requirements first (layer caching: deps rarely change)
COPY app/requirements.txt .

# Install dependencies into a local folder (no venv needed)
RUN pip install --upgrade pip && \
    pip install --prefix=/install --no-cache-dir -r requirements.txt

# ─────────────────────────────────────────────────────────────────
# Stage 2: Tester — run tests before building final image
# ─────────────────────────────────────────────────────────────────
FROM builder AS tester

WORKDIR /app

COPY --from=builder /install /usr/local
COPY app/ ./app/
COPY tests/ ./tests/

RUN pip install pytest pytest-cov --no-cache-dir && \
    pytest tests/ -v --cov=app --cov-report=term-missing

# ─────────────────────────────────────────────────────────────────
# Stage 3: Production — lean final image (no test deps)
# ─────────────────────────────────────────────────────────────────
FROM python:3.11-slim AS production

LABEL maintainer="Dharshan R <ramesh.r88442202@gmail.com>"
LABEL version="1.0.0"
LABEL description="CI/CD Demo App - Multi-stage Docker build"

WORKDIR /app

# Copy installed deps from builder (NOT tester — keeps image small)
COPY --from=builder /install /usr/local

# Copy only app source
COPY app/ .

# Create non-root user for security best practices
RUN addgroup --system appgroup && \
    adduser --system --ingroup appgroup appuser && \
    chown -R appuser:appgroup /app

USER appuser

ENV PORT=5000
ENV ENVIRONMENT=production
ENV APP_VERSION=1.0.0

EXPOSE 5000

HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:5000/health')"

CMD ["python", "app.py"]
