# syntax=docker/dockerfile:1

#### 1️⃣ BASE STAGE ####
ARG PYTHON_VERSION=3.14
# bump this once and it propagates everywhere
FROM python:${PYTHON_VERSION}-slim AS base
# Build‑time environment
# Shared configuration – runs only once and is inherited by later stages
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    UV_COMPILE_BYTECODE=1 \
    UV_LINK_MODE=copy \
    UV_CACHE_DIR=/root/.cache/uv \
    UV_TOOL_BIN_DIR=/usr/local/bin

    # Create a non‑root user
    ARG UID=10001 
    ARG GID=10001 
    RUN addgroup --system --gid "${GID}" appuser && \
    adduser --system --uid "${UID}" --ingroup appuser appuser
    
WORKDIR /app

#### 2️⃣ BUILDER STAGE ####
FROM base AS builder

# OS‑level build dependencies (only needed while building the venv)
RUN apt update \
    && apt install -y --no-install-recommends \
    libpq5 \
    build-essential \
    gcc \
    && apt clean \
    && rm -rf /var/lib/apt/lists/*

# Pull UV from its official image
COPY --link --from=ghcr.io/astral-sh/uv:0.8.23 /uv /uvx /bin/

# Create a virtual environment and install locked dependencies
RUN --mount=type=cache,target=/root/.cache/uv \
    --mount=type=bind,source=uv.lock,target=uv.lock \
    --mount=type=bind,source=pyproject.toml,target=pyproject.toml \
    uv sync --locked --dev --no-install-project --no-editable

############################
# 3️⃣  Runtime stage
############################
FROM base AS runtime

# Bring the compiled virtual‑env from the builder
COPY --link --from=builder --chown=appuser:appuser /app/.venv /app/.venv
# Ensure the venv is on PATH for the final container
ENV PATH="/app/.venv/bin:$PATH"   

RUN chown -R appuser:appuser /app \
    && chmod -R u=rwX,go-rwx /app
# Switch to the non‑root user *before* copying source code
USER appuser

COPY --link --chown=appuser:appuser . .

EXPOSE 8000

ENTRYPOINT ["./wait-for-it.sh", "db:5432", "--"]
CMD ["./entrypoint.sh"]