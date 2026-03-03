.PHONY: help test lint format typecheck docker-test

.DEFAULT_GOAL := help

help: ## Show available commands
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-15s\033[0m %s\n", $$1, $$2}'

test: ## Run tests
	uv run pytest -vv

lint: ## Run linters
	ruff check .

format: ## Format code
	uv run ruff format .

typecheck: ## Run type checking
	uv run mypy src/

docker-test: ## Run tests in Docker
	docker build -t palindrome . && docker run --rm palindrome