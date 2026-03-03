# Palindrome

A TDD exercise implementing a palindrome checker in Python.

## Prerequisites

- [Docker](https://www.docker.com/) (recommended), or
- [uv](https://docs.astral.sh/uv/) with Python 3.14+

## Quick Start

### With Docker

```bash
make docker-test
```

### With uv

```bash
uv sync
make test
```

## Available Commands

```bash
make              # Show all available commands
make test         # Run tests
make lint         # Run linters
make format       # Format code
make typecheck    # Run type checking
make docker-test  # Run tests in Docker
```

## Development

This project uses pre-commit hooks for code quality:

```bash
pre-commit install
pre-commit install --hook-type commit-msg
```

### Tooling

- **pytest** — test runner with coverage
- **ruff** — linting and formatting
- **mypy** — static type checking
- **gitlint** — commit message linting
- **bandit** — security linting

## Commit Messages

This project uses [Conventional Commits](https://www.conventionalcommits.org/):

```
feat: add palindrome implementation
test: add edge case for empty string
refactor: simplify character filtering
docs: add project README
chore: configure pre-commit hooks
```

## Project Structure

```
├── src/
│   ├── __init__.py
│   └── main.py
├── test/
│   └── unit/
│       └── test_is_palindrome.py
├── Makefile
├── Dockerfile
├── pyproject.toml
└── .pre-commit-config.yaml
```
