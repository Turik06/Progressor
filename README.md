# Progressor

Progressor is a CLI module for the Learning & Knowledge OS. It analyzes a target Git repository to find evidence of applied skills (artifacts like tests, Dockerfiles, etc.) based on a defined competency map.

## Requirements
- Python 3.10+
- [uv](https://github.com/astral-sh/uv)

## Local Launch via uv

1. Install dependencies:
   ```bash
   uv sync
   ```
2. Run tests (with coverage):
   ```bash
   uv run pytest --cov=src/progressor tests/
   ```
3. Run the CLI:
   ```bash
   uv run progressor --repo . --map competency_map.yaml --out evidence_report.json
   ```

## Local Launch via Docker

1. Build the image:
   ```bash
   docker build -t progressor .
   ```
2. Run the CLI against a local repo:
   ```bash
   docker run -v $(pwd):/data progressor --repo /data --map /data/competency_map.yaml --out /data/evidence_report.json
   ```

## Architecture

1. **Config/Rules Parser**: Parses the `competency_map.yaml` file into rules.
2. **Repo Analyzer**: Scans the repository for matching files or regex patterns in file content.
3. **Evidence Generator**: Generates `evidence_report.json` with skill presence and confidence scores.
