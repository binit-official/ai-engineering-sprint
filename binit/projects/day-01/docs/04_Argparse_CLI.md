# Day 1 — argparse and Command-Line Interfaces

## 1. CLI

A Command-Line Interface allows users to interact
with an application through terminal commands.

A CLI makes applications configurable without
requiring source-code modifications.

## 2. argparse

argparse is a Python standard library module for
building command-line interfaces.

It supports argument parsing, type conversion,
required arguments, default values, help messages
and error handling.

## 3. Important Methods

| Method | Purpose |
|---|---|
| ArgumentParser() | Create an argument parser |
| add_argument() | Define an argument |
| parse_args() | Parse supplied arguments |
| parser.error() | Report an error and exit |

## 4. Application Arguments

| Argument | Type | Required | Default |
|---|---|---|---|
| --input | Path | Yes | None |
| --output | Path | Yes | None |
| --min-score | float | No | 40.0 |

## 5. Application Architecture

Terminal arguments
    -> Argument parsing
    -> CSV loading
    -> Marks processing
    -> JSON report generation

The CLI handles input/output operations.

The processor independently handles validation
and business logic.

## 6. pathlib

pathlib provides an object-oriented interface
for working with filesystem paths.

It supports path inspection, file operations
and cross-platform path manipulation.

## 7. CSV and JSON

csv.DictReader converts CSV records into dictionaries.

CSV values are ordinarily represented as strings.

json.dump serializes Python objects into JSON
and writes the result to a file.

json.dumps returns a JSON-formatted string.

## 8. Module Execution

The following command executes the CLI as a module:

```powershell
uv run --locked python -m src.cli --input data/data.csv --output out.json --min-score 40
```

The __name__ == "__main__" guard prevents the CLI
from automatically executing when imported.

## 9. Error Handling

The CLI handles file errors, invalid configuration
and CSV parsing errors.

The application requires a score column in the CSV.

It rejects identical input and output paths to
prevent accidental replacement of the input file.

An invalid individual score is skipped by the
processor, while an invalid threshold causes
the CLI to report an error.

## 10. Exit Codes

Exit code 0 indicates successful execution.

argparse reports usage errors using exit code 2.

## 11. Testable CLI Design

main() accepts an optional list of arguments.

This allows tests to invoke the CLI directly
without requiring manual terminal interaction.

## 12. AI Engineering Applications

CLIs are useful for:

- Dataset preprocessing.
- Model evaluation.
- Batch inference.
- RAG document ingestion.
- Report generation.
- Experiment configuration.
- Automation and scheduled pipelines.

## Interview Questions and Answers

### Q1. What is argparse?

argparse is a Python standard library module
for defining and parsing command-line arguments.

### Q2. What is the difference between positional
and optional arguments?

Positional arguments are identified by position.

Named options are identified by flags.

Named options may also be mandatory when
required=True is configured.

### Q3. Why use argparse instead of sys.argv directly?

argparse provides built-in argument validation,
type conversion, help messages and defaults.

Using sys.argv directly requires implementing
these features manually.

### Q4. What does type=float do in add_argument()?

It converts the supplied argument into a float
and reports an error if conversion fails.

### Q5. What is pathlib?

pathlib provides object-oriented filesystem path
operations and supports cross-platform development.

### Q6. What is the difference between json.dump
and json.dumps?

json.dump writes JSON to a file-like object.

json.dumps returns a JSON-formatted string.

### Q7. Why use the __main__ guard?

It allows a module to execute its entry point
when run directly without executing that entry
point automatically when imported.

### Q8. Why separate the CLI from the processor?

It keeps business logic independent of file
operations and user interaction.

This improves reusability and testability.

### Q9. Why accept argv in main()?

It allows command-line arguments to be supplied
programmatically during automated tests.

### Q10. What does Python's -m option do?

It executes a module using its module name.

## Official References

- https://docs.python.org/3/library/argparse.html
- https://docs.python.org/3/library/pathlib.html
- https://docs.python.org/3/library/csv.html
- https://docs.python.org/3/library/json.html