.PHONY: install run test coverage clean docker-build docker-run lint help

# Variables
APP_NAME := addressbook-api
PYTHON := python3

# Default target
.DEFAULT_GOAL := help

## Install dependencies
install:
	@echo "Installing dependencies..."
	@$(PYTHON) -m pip install --upgrade pip
	@pip install -r requirements.txt
	@pip install -r requirements-dev.txt

## Run the application
run:
	@uvicorn main:app --host 0.0.0.0 --port 8080 --reload

## Run all tests
test:
	@echo "Running tests..."
	@pytest -v

## Run tests with coverage
coverage:
	@echo "Running tests with coverage..."
	@pytest --cov=app --cov-report=term-missing --cov-report=html

## Check coverage threshold (80%)
coverage-check: coverage
	@echo ""
	@echo "Checking coverage threshold..."
	@pytest --cov=app --cov-fail-under=80

## Clean build artifacts
clean:
	@echo "Cleaning..."
	@rm -rf __pycache__ .pytest_cache htmlcov .coverage coverage.xml
	@find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	@find . -type f -name "*.pyc" -delete 2>/dev/null || true

## Build Docker image
docker-build:
	@echo "Building Docker image..."
	@docker build -t $(APP_NAME):latest .

## Run Docker container
docker-run:
	@echo "Running Docker container..."
	@docker run -p 8080:8080 $(APP_NAME):latest

## Run linter
lint:
	@echo "Running linter..."
	@pip install ruff
	@ruff check .

## Format code
format:
	@echo "Formatting code..."
	@pip install ruff
	@ruff format .

## Type check
typecheck:
	@echo "Running type checker..."
	@pip install mypy
	@mypy app --ignore-missing-imports

## Show help
help:
	@echo "Available targets:"
	@echo ""
	@echo "  install        - Install dependencies"
	@echo "  run            - Run the application locally"
	@echo "  test           - Run all tests"
	@echo "  coverage       - Run tests with coverage report"
	@echo "  coverage-check - Verify coverage meets 80% threshold"
	@echo "  clean          - Clean build artifacts"
	@echo "  docker-build   - Build Docker image"
	@echo "  docker-run     - Run Docker container"
	@echo "  lint           - Run linter"
	@echo "  format         - Format code"
	@echo "  typecheck      - Run type checker"
	@echo "  help           - Show this help message"
