FROM ghcr.io/astral-sh/uv:0.11.6 AS uv
FROM python:3.12-slim-bookworm
COPY --from=uv /uv /usr/local/bin/uv
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 \
    UV_PYTHON_DOWNLOADS=never UV_NO_CACHE=1 PATH="/app/.venv/bin:$PATH"
RUN sed -i 's|http://deb.debian.org|https://deb.debian.org|g' /etc/apt/sources.list.d/debian.sources \
    && apt-get update && apt-get install -y --no-install-recommends cron tzdata util-linux \
    && rm -rf /var/lib/apt/lists/*
ARG CNE_UID=1000
ARG CNE_GID=1000
RUN groupadd --gid "$CNE_GID" cne \
    && useradd --uid "$CNE_UID" --gid cne --no-create-home --home-dir /home/cne cne
WORKDIR /app
COPY . .
RUN uv sync --locked --no-dev --no-editable --python /usr/local/bin/python \
    && cne serve --help >/dev/null && cne schedule --help >/dev/null
