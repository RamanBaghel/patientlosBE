# python 3.12 base image
FROM python:3.12-trixie
RUN apt-get update && apt-get install -y --no-install-recommends libgomp1 && rm -rf /var/lib/apt/lists/*

# get uv
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

# no dev dependencies in the container
ENV UV_NO_DEV=1
WORKDIR /code

# files needed to install the packages
COPY pyproject.toml pyproject.toml
COPY uv.lock uv.lock
COPY README.md README.md
COPY src src

# install packages from uv.lock
RUN uv sync --locked

# api code, schemas, services and model
COPY api api
COPY schemas schemas
COPY services services
COPY models models

# start the api on port 8080 (cloud run default)
CMD ["uv", "run", "uvicorn", "api.main:app", "--host", "0.0.0.0", "--port", "8080"]
