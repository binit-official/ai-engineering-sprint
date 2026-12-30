"""Automated integration tests for the marks CLI."""

import json
from pathlib import Path

import pytest

from src.cli import main


@pytest.fixture
def csv_file(tmp_path: Path) -> Path:
    """Create an isolated CSV input file."""
    path = tmp_path / "students.csv"

    path.write_text(
        "name,score\nAman,82\nRiya,39\nNeha,40\nKabir,82\nDev,-5\n",
        encoding="utf-8",
    )

    return path


def test_cli_generates_report(
    csv_file: Path,
    tmp_path: Path,
) -> None:
    """Verify successful CSV-to-JSON processing."""
    output = tmp_path / "report.json"

    exit_code = main(
        [
            "--input",
            str(csv_file),
            "--output",
            str(output),
        ]
    )

    assert exit_code == 0
    assert output.exists()

    report = json.loads(output.read_text(encoding="utf-8"))

    assert report == {
        "count": 4,
        "avg": 60.75,
        "passed": 3,
        "failed": 1,
        "skipped": 1,
    }


def test_cli_custom_threshold(
    csv_file: Path,
    tmp_path: Path,
) -> None:
    """Verify that CLI threshold configuration is applied."""
    output = tmp_path / "report.json"

    main(
        [
            "--input",
            str(csv_file),
            "--output",
            str(output),
            "--min-score",
            "80",
        ]
    )

    report = json.loads(output.read_text(encoding="utf-8"))

    assert report["passed"] == 2
    assert report["failed"] == 2


def test_cli_invalid_threshold(
    csv_file: Path,
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """Verify CLI handling of an invalid threshold."""
    output = tmp_path / "report.json"

    with pytest.raises(SystemExit) as error:
        main(
            [
                "--input",
                str(csv_file),
                "--output",
                str(output),
                "--min-score",
                "150",
            ]
        )

    assert error.value.code == 2
    assert "Minimum score" in capsys.readouterr().err
    assert not output.exists()


def test_cli_missing_input(
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """Verify handling of a missing input file."""
    output = tmp_path / "report.json"

    with pytest.raises(SystemExit) as error:
        main(
            [
                "--input",
                str(tmp_path / "missing.csv"),
                "--output",
                str(output),
            ]
        )

    assert error.value.code == 2
    assert "error:" in capsys.readouterr().err
    assert not output.exists()


def test_cli_rejects_same_path(csv_file: Path) -> None:
    """Verify that the CLI protects the input file."""
    original = csv_file.read_text(encoding="utf-8")

    with pytest.raises(SystemExit) as error:
        main(
            [
                "--input",
                str(csv_file),
                "--output",
                str(csv_file),
            ]
        )

    assert error.value.code == 2
    assert csv_file.read_text(encoding="utf-8") == original


def test_cli_help(capsys: pytest.CaptureFixture[str]) -> None:
    """Verify that the CLI provides helpful documentation."""
    with pytest.raises(SystemExit) as error:
        main(["--help"])

    assert error.value.code == 0

    output = capsys.readouterr().out

    assert "--input" in output
    assert "--output" in output
    assert "--min-score" in output


def test_cli_missing_score_column(tmp_path: Path) -> None:
    """Verify rejection of a CSV without the required column."""
    source = tmp_path / "invalid.csv"
    output = tmp_path / "report.json"

    source.write_text("name,age\nAman,20\n", encoding="utf-8")

    with pytest.raises(SystemExit) as error:
        main(
            [
                "--input",
                str(source),
                "--output",
                str(output),
            ]
        )

    assert error.value.code == 2
    assert not output.exists()
