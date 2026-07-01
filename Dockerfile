FROM python:3.10-slim

WORKDIR /app

# Install uv
RUN pip install uv

# Copy project files
COPY pyproject.toml .
COPY src/ ./src/

# Install dependencies
RUN uv sync --no-dev

ENTRYPOINT ["uv", "run", "progressor"]
CMD ["--help"]
