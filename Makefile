.PHONY: install dev test lint format docs clean run-api run-gui

install:
	uv sync

dev:
	uv sync --all-extras

test:
	uv run pytest -v --cov=src/xaloac --cov-report=html

test-parallel:
	uv run pytest -v -n auto --cov=src/xaloac

lint:
	uv run ruff check src tests
	uv run mypy src

format:
	uv run ruff format src tests
	uv run isort src tests

docs:
	uv run mkdocs build

benchmark:
	uv run pytest tests/benchmarks/ -v --benchmark-only

run-api:
	uv run xaloac-api

run-gui:
	uv run xaloac-gui

run-cli:
	uv run xaloac --help

clean:
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	rm -rf .coverage htmlcov .mypy_cache .ruff_cache dist build

docker-build:
	docker build -t xaloac-enterprise .

docker-run:
	docker-compose up -d

release:
	uv build
	uv publish