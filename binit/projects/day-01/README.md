# Day 1 — Python Tooling and Tested Marks Processor

A modular Python CLI that validates student marks from CSV files and generates JSON reports.

## Setup

Requires Python 3.11 or later and uv. Run commands from the `day-01` directory.

```powershell
uv sync --locked
```

## Usage

```powershell
uv run --locked python -m src.cli --input data/data.csv --output out.json --min-score 40
uv run --locked python -m src.cli --help
uv run --locked python main.py
```

Expected report for the included sample CSV:

```json
{
    "count": 4,
    "avg": 60.75,
    "passed": 3,
    "failed": 1,
    "skipped": 3
}
```

## Interface Contract

`process_records(rows, *, min_score=40.0)` returns a dictionary with `count`, `avg`, `passed`, `failed`, and `skipped`.

- Valid scores are numbers or numeric strings between 0 and 100 inclusive.
- Missing scores, booleans, non-finite numbers and invalid values are skipped.
- The passing threshold is inclusive and configurable.
- If no valid scores exist, `avg` is `None` (JSON `null`).
- Input records are not modified.

## Project Structure

- `src/processor.py`: Score validation and statistical reporting.
- `src/cli.py`: Argument parsing, CSV input and JSON output.
- `src/decorators.py`: Execution timing using `perf_counter` and `wraps`.
- `src/generators.py`: Lazy line-by-line file reading using `yield from`.
- `tests/`: Processor, CLI and utility tests.
- `data/data.csv`: Sample dataset.
- `main.py`: Demonstration and sanity checks.
- `pyproject.toml` and `uv.lock`: Project configuration and dependency lockfile.

## Testing and Code Quality

```powershell
uv run --locked pytest -v
uv run --locked ruff check .
uv run --locked ruff format --check .
```

The suite contains 42 test cases: 30 processor tests, 7 CLI tests and 5 utility tests.

It includes fixtures, parameterization, temporary files, error handling and deterministic timing tests.

## Complexity and Limitations

The processor takes O(n) time and O(n) auxiliary space for n bounded-size records.

The CLI materializes input rows.

The separate streaming generator uses O(1) auxiliary space relative to the number of lines, assuming bounded line lengths and incremental consumption.

The timer prints elapsed time in milliseconds. It does not export production telemetry.

## AI Engineering Relevance

These patterns apply to dataset validation, model evaluation, inference timing, document ingestion and reliable agent-tool testing.