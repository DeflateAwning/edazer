# Contributing

## Environment Setup

1. Clone repo.
2. Install `uv`.
3. Run `uv venv` to create a virtual environment.
4. Run `uv sync --dev` to install dependencies with dev environment.

## Running Tests

1. Follow the Environment Setup guide.
2. Run `uv run pytest tests/` to run the unit tests.

Tests must pass, and are checked in the CI pipeline (GitHub Actions).
