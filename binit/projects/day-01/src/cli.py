"""Command-line interface for the marks processor."""

import argparse
import csv
import json
from pathlib import Path

from src.processor import ProcessorReport, process_records


def load_records(path: Path) -> list[dict[str, object]]:
    """Load student records from a CSV file."""
    with path.open("r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file, strict=True)

        if not reader.fieldnames or "score" not in reader.fieldnames:
            raise ValueError("CSV file must contain a score column.")

        return [dict(row) for row in reader]


def write_report(report: ProcessorReport, path: Path) -> None:
    """Write the processed report to a JSON file."""
    with path.open("w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)


def main(argv: list[str] | None = None) -> int:
    """Parse CLI arguments and generate a marks report."""
    parser = argparse.ArgumentParser(
        description="Validate student marks and generate a JSON report."
    )

    parser.add_argument(
        "--input",
        type=Path,
        required=True,
        help="Path to the input CSV file.",
    )

    parser.add_argument(
        "--output",
        type=Path,
        required=True,
        help="Path to the output JSON file.",
    )

    parser.add_argument(
        "--min-score",
        type=float,
        default=40.0,
        help="Minimum passing score (default: 40).",
    )

    args = parser.parse_args(argv)

    try:
        if args.input.resolve() == args.output.resolve():
            raise ValueError("Input and output files must be different.")

        rows = load_records(args.input)
        report = process_records(
            rows,
            min_score=args.min_score,
        )
        write_report(report, args.output)

    except (OSError, ValueError, csv.Error) as error:
        parser.error(str(error))

    print(f"Report generated: {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
