.PHONY: install test lint run clean

install:
	uv sync

test:
	uv run pytest --cov=src/progressor tests/ --cov-report=term-missing

lint:
	uv run mypy src/progressor

run:
	uv run progressor --repo . --map competency_map.yaml

clean:
	rm -rf .pytest_cache
	rm -rf .coverage
	rm -rf .mypy_cache
