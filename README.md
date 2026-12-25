# AI Engineering Sprint

A 33-day hands-on AI Engineering learning sprint.

## Contributors

- Binit
- Arman

## Objectives

- Strengthen Python and software engineering fundamentals.
- Learn machine learning and deep learning.
- Build production-ready LLM applications.
- Develop RAG pipelines and AI agents.
- Learn AI deployment, evaluation and system design.
- Build an industry-ready AI engineering portfolio.

## Technology Stack

- Python 3.11 - Engineering projects
- Python 3.13 - Learning notebooks
- uv - Dependency management
- Jupyter - Interactive learning
- Ruff - Linting and formatting
- Gitleaks - Secret detection
- Pre-commit - Automated code quality checks
- Docker - Containerization
- Ollama - Local LLM inference
- Gemini API - Cloud LLM inference
- Google Colab and Kaggle - GPU computing

## Getting Started

Prerequisites: Git, uv and Gitleaks.

```bash
uv python install 3.11 3.13
uv sync --locked
uv run pre-commit install
uv venv .venv-notebooks --python 3.13
uv pip install --python .venv-notebooks ipykernel==7.4.0
```

Create a local .env file using .env.example as a template.
Never commit API keys or credentials.

## Code Quality

```bash
uv run ruff check .
uv run ruff format --check .
uv run pre-commit run --all-files
```

## Collaboration Rules

- Work on separate feature branches.
- Submit pull requests to the main branch.
- Obtain at least one peer approval before merging.
- Never commit secrets or credentials.
- Keep code clean, tested and documented.

## Budget

Target expenditure: INR 0.

Use free-tier APIs, local models and free cloud GPU resources.
