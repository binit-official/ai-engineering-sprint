# Day 1 — uv and Python Project Management

## 1. Introduction

uv is a Python package and project management tool
written in Rust.

It provides a unified workflow for dependency
management, virtual environments, Python version
management, dependency resolution and project
execution.

## 2. Virtual Environments

A virtual environment is an isolated Python
environment containing an interpreter and installed
packages.

Virtual environments allow projects to use different
package versions without interfering with each other.

The .venv directory contains the generated project
environment and should not be committed to Git.

## 3. Dependencies

A dependency is an external package required by
a project or one of its packages.

### Direct Dependencies

Packages explicitly declared by the project.

### Transitive Dependencies

Packages required by other dependencies.

### Runtime Dependencies

Packages required to execute the application's
runtime functionality.

### Development Dependencies

Packages used for testing, linting, formatting
and other development activities.

pytest and Ruff are development dependencies
in this project.

## 4. pyproject.toml

pyproject.toml is a standardized TOML configuration
file containing project metadata, dependency
requirements and tool configuration.

It declares the project's requirements rather
than necessarily specifying every resolved
transitive dependency version.

## 5. uv.lock

uv.lock records resolved dependency information,
including package versions and dependency
relationships.

It improves reproducibility by allowing developers
to recreate consistent dependency environments.

Both pyproject.toml and uv.lock should be committed
to version control.

## 6. Python Version Management

.python-version specifies the requested Python
version for the project.

The requires-python field in pyproject.toml
declares the project's supported Python versions.

These two settings serve different purposes.

## 7. Important uv Commands

| Command | Purpose |
|---|---|
| `uv init` | Initialize a project |
| `uv add` | Add a dependency |
| `uv add --dev` | Add a development dependency |
| `uv remove` | Remove a dependency |
| `uv lock` | Resolve and update the lockfile |
| `uv sync` | Synchronize the project environment |
| `uv run` | Execute within the project environment |
| `uv run --locked` | Execute without allowing lockfile updates |

## 8. Project Initialization

The Day 1 application is initialized as an independent
uv project inside the existing Git repository.

The project uses Python 3.11 and does not require
a separate Git repository.

pytest and Ruff are installed as development
dependencies.

## 9. Why uv Matters in AI Engineering

AI applications often depend on multiple libraries
for model inference, data processing, API development
and evaluation.

Inconsistent dependency versions can introduce
compatibility problems and make experiments difficult
to reproduce.

uv helps teams maintain consistent project
environments and simplifies development setup.

## 10. Best Practices

- Use isolated environments for projects.
- Declare required dependencies explicitly.
- Separate runtime and development dependencies.
- Commit pyproject.toml and uv.lock.
- Do not commit virtual environments or credentials.
- Use locked execution for reproducible quality checks.
- Review dependency changes before committing them.

## Official Reference

https://docs.astral.sh/uv/


## Interview Questions and Answers

### Q1. What is uv?

uv is a Python package and project management tool
that combines dependency management, environment
management, dependency resolution and project
execution.

### Q2. Why do modern Python teams use uv instead of separate pip and venv workflows?

uv integrates several project management
responsibilities into a unified workflow and
supports reproducible dependency resolution
through lockfiles.

### Q3. What is the difference between pyproject.toml and uv.lock?

pyproject.toml declares project metadata,
requirements and configuration.

uv.lock records resolved dependency information
for reproducible environments.

### Q4. Why do we use virtual environments?

Virtual environments isolate project dependencies
and prevent unrelated projects from interfering
with one another.

### Q5. What is a transitive dependency?

A transitive dependency is a package required
indirectly through another dependency.

### Q6. What is the difference between uv sync and uv run?

uv sync synchronizes the project environment
with its requirements and lockfile.

uv run executes a command in the managed
project environment, ensuring the environment
is ready when necessary.

### Q7. Why should uv.lock be committed but .venv should not?

The lockfile records dependency resolution and
helps recreate the environment.

The virtual environment contains generated,
machine-specific files that can be recreated.

## Additional Interview Questions

### Q. Why should .venv not be committed to Git?

A virtual environment contains installed packages,
executables and machine-specific configuration.

It can be large, platform-dependent and unnecessary
to distribute through version control.

Developers can recreate the environment using
pyproject.toml, uv.lock and uv sync --locked.

### Q. Why install pytest and Ruff as development dependencies?

pytest and Ruff are used for testing, linting
and formatting during development.

They are not required by the application's
runtime business logic.

Separating development dependencies allows
production environments to exclude unnecessary
development tools.

### Q. How can two Python projects use different versions of the same package?

Each project can maintain its own isolated
virtual environment.

The environments contain their respective package
versions without interfering with one another.

This prevents dependency conflicts and allows
projects to evolve independently.

### Q. What is a dependency conflict?

A dependency conflict occurs when package version
requirements cannot be satisfied together within
the same environment.

Separate project environments can prevent conflicts
between independent projects.

Conflicting requirements within a single project
must still be resolved.