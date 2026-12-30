# Day 1 — Clean Repository Structure and Ruff

## 1. Clean Repository Structure

A clean repository structure organizes application
components according to their responsibilities.

It improves readability, maintainability, collaboration,
testability and the ability to extend an application.

### Separation of Responsibilities

| Directory | Responsibility |
|---|---|
| src/ | Application source code |
| tests/ | Automated tests |
| data/ | Sample datasets |
| docs/ | Technical documentation |

### Python Packages

A Python package organizes related modules.

An __init__.py file identifies a regular Python package.

Python also supports namespace packages without
an __init__.py file.

Our application uses an explicit src package to
organize its processing and command-line modules.

### Benefits

- Predictable file locations.
- Easier navigation.
- Independent testing.
- Reduced coupling between components.
- Improved collaboration and code review.

## 2. Code Quality

Code quality includes correctness, readability,
maintainability, consistency and reliability.

Automated development tools help enforce quality
standards across a software engineering team.

## 3. Ruff

Ruff is a Python linter and formatter written in Rust.

It provides automated checks and formatting for
Python source code.

### Linting

Linting analyzes source code for potential errors,
undesirable patterns and convention violations.

Examples include:

- Unused imports.
- Undefined names.
- Unused local variables.
- Incorrect import organization.
- Outdated Python syntax.

### Formatting

Formatting standardizes the visual structure of code.

It improves consistency in areas such as:

- Whitespace.
- Indentation.
- Quotation marks.
- Line wrapping.

Formatting generally aims to preserve program
semantics.

## 4. Ruff Configuration

Ruff can be configured using pyproject.toml.

Our Day 1 configuration is:

```toml
[tool.ruff]
line-length = 100
target-version = "py311"

[tool.ruff.lint]
select = ["E", "F", "I", "UP"]
```

### Configuration Parameters

line-length specifies the preferred line width used
by formatting and applicable lint rules.

target-version specifies the Python version targeted
by Ruff's analysis and modernization rules.

select specifies the enabled lint rule categories.

### Rule Categories

| Category | Description |
|---|---|
| E | pycodestyle errors |
| F | Pyflakes checks |
| I | Import organization |
| UP | Python syntax modernization |

## 5. Ruff Commands

| Command | Purpose |
|---|---|
| `ruff check .` | Analyze source code |
| `ruff check --fix .` | Apply supported lint fixes |
| `ruff format .` | Format source code |
| `ruff format --check .` | Verify formatting without modifying files |

In a uv-managed project, execute these commands
using uv run --locked.

## 6. Safe Automatic Fixes

Automatic fixes should be reviewed before committing.

Some fixes can change program behaviour. Ruff
distinguishes safe and unsafe fixes.

Unsafe fixes should not be applied blindly.

After modifying source code, rerun the automated
tests to verify expected behaviour.

## 7. Linting vs Formatting vs Testing

Linting detects potential source-code problems.

Formatting standardizes code appearance.

Testing verifies expected program behaviour.

These activities complement one another.

Passing linting and formatting checks does not
guarantee that an application is logically correct.

## 8. AI Engineering Applications

Consistent code quality is important when developing:

- Model inference services.
- Data-processing pipelines.
- RAG applications.
- Agent tool implementations.
- Model evaluation frameworks.
- Backend APIs.

A modular structure and automated quality checks
make AI applications easier to maintain and extend.

## Official Reference

https://docs.astral.sh/ruff/


## Interview Questions and Answers

### Q1. What is Ruff?

Ruff is a Python linter and formatter that
automates source-code quality checks and formatting.

### Q2. What is the difference between linting and formatting?

Linting identifies potential errors, undesirable
patterns and convention violations.

Formatting standardizes the visual structure
of source code.

### Q3. What is the difference between linting and testing?

Linting analyzes source code for potential problems.

Testing executes code to verify expected behaviour.

Passing lint checks does not guarantee correctness.

### Q4. What is the purpose of __init__.py?

It identifies a directory as a regular Python package.

It can also contain package initialization logic.

Namespace packages can exist without this file.

### Q5. Why maintain separate src and tests directories?

Separating application code from test code improves
organization, maintainability and test discovery.

It also makes the application's responsibilities
clearer to other developers.

### Q6. What is the difference between ruff format and ruff format --check?

ruff format modifies files to apply formatting.

ruff format --check verifies whether files are
formatted without modifying them.

### Q7. Why should we avoid blindly applying unsafe automatic fixes?

Unsafe fixes may change runtime behaviour.

Developers should understand the proposed changes
and verify them through appropriate tests.

### Q8. Why configure target-version in Ruff?

It helps Ruff analyze and modernize code according
to the project's targeted Python version.