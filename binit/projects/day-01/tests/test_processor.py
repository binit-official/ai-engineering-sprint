"""Automated tests for the marks processor."""

import copy
from pathlib import Path

import pytest

from src.cli import load_records
from src.processor import parse_score, process_records


def test_process_records_happy_path() -> None:
    """Verify processing of valid student scores."""
    rows = [
        {"score": 82},
        {"score": 39},
        {"score": 40},
        {"score": 82},
    ]

    report = process_records(rows)

    assert report == {
        "count": 4,
        "avg": 60.75,
        "passed": 3,
        "failed": 1,
        "skipped": 0,
    }


def test_process_records_empty_input() -> None:
    """Verify that empty input produces an empty report."""
    report = process_records([])

    assert report == {
        "count": 0,
        "avg": None,
        "passed": 0,
        "failed": 0,
        "skipped": 0,
    }


def test_process_records_invalid_scores() -> None:
    """Verify that invalid scores are skipped."""
    rows = [
        {"score": 80},
        {"score": -5},
        {"score": 105},
        {"score": "invalid"},
        {"score": True},
        {"score": None},
    ]

    report = process_records(rows)

    assert report["count"] == 1
    assert report["avg"] == 80.0
    assert report["passed"] == 1
    assert report["failed"] == 0
    assert report["skipped"] == 5


def test_process_records_missing_score() -> None:
    """Verify that records without scores are skipped."""
    rows = [
        {"name": "Aman", "score": 80},
        {"name": "Riya"},
    ]

    report = process_records(rows)

    assert report["count"] == 1
    assert report["skipped"] == 1


def test_process_records_tied_scores() -> None:
    """Verify that duplicate scores are counted independently."""
    rows = [
        {"score": 80},
        {"score": 80},
        {"score": 40},
        {"score": 40},
    ]

    report = process_records(rows)

    assert report["count"] == 4
    assert report["avg"] == 60.0
    assert report["passed"] == 4
    assert report["failed"] == 0


def test_process_records_custom_threshold() -> None:
    """Verify that callers can configure the passing threshold."""
    rows = [
        {"score": 80},
        {"score": 60},
        {"score": 40},
    ]

    report = process_records(rows, min_score=60)

    assert report["passed"] == 2
    assert report["failed"] == 1


def test_process_records_invalid_threshold() -> None:
    """Verify that an invalid threshold raises ValueError."""
    with pytest.raises(ValueError, match="Minimum score"):
        process_records([], min_score=150)


def test_process_records_fractional_average() -> None:
    """Verify average calculations with fractional scores."""
    rows = [
        {"score": 0.1},
        {"score": 0.2},
    ]

    report = process_records(rows)

    assert report["avg"] == pytest.approx(0.15)


def test_parse_score_numeric_string() -> None:
    """Verify that numerical strings are converted."""
    assert parse_score("82.5") == 82.5


def test_parse_score_zero() -> None:
    """Verify that zero remains a valid score."""
    assert parse_score(0) == 0.0


@pytest.fixture
def sample_rows() -> list[dict[str, object]]:
    """Provide reusable student records."""
    return [
        {"score": 82},
        {"score": 39},
        {"score": "40"},
        {"score": 82},
        {"score": -5},
    ]


def test_sample_rows_report(
    sample_rows: list[dict[str, object]],
) -> None:
    """Verify the complete report using fixture data."""
    report = process_records(sample_rows)

    assert report == {
        "count": 4,
        "avg": 60.75,
        "passed": 3,
        "failed": 1,
        "skipped": 1,
    }


def test_sample_rows_custom_threshold(
    sample_rows: list[dict[str, object]],
) -> None:
    """Verify a custom threshold using fixture data."""
    report = process_records(sample_rows, min_score=80)

    assert report["passed"] == 2
    assert report["failed"] == 2


@pytest.mark.parametrize(
    "score, expected_passed",
    [
        (0, 0),
        (39.99, 0),
        (40, 1),
        (100, 1),
    ],
)
def test_score_boundaries(
    score: float,
    expected_passed: int,
) -> None:
    """Verify valid score boundaries and passing classification."""
    report = process_records([{"score": score}])

    assert report["count"] == 1
    assert report["passed"] == expected_passed
    assert report["failed"] == 1 - expected_passed
    assert report["skipped"] == 0


@pytest.mark.parametrize(
    "value",
    [
        float("nan"),
        float("inf"),
        float("-inf"),
        [],
        " ",
        False,
    ],
)
def test_parse_score_rejects_invalid(value: object) -> None:
    """Verify that unsupported score values are rejected."""
    assert parse_score(value) is None


@pytest.mark.parametrize(
    "threshold",
    [-1, 101, float("nan"), True],
)
def test_invalid_thresholds(threshold: float) -> None:
    """Verify rejection of invalid threshold configurations."""
    with pytest.raises(ValueError, match="Minimum score"):
        process_records([], min_score=threshold)


def test_process_records_all_invalid() -> None:
    """Verify that all invalid records are skipped."""
    rows = [{"score": -10}, {"score": 110}, {"score": "abc"}, {}]

    expected = {
        "count": 0,
        "avg": None,
        "passed": 0,
        "failed": 0,
        "skipped": 4,
    }

    report = process_records(rows)

    assert report == expected


def test_process_records_does_not_modify_input() -> None:
    """Verify that processing does not modify the input."""
    rows = [{"score": "80"}, {"score": 40}, {"score": -5}]
    original_rows = copy.deepcopy(rows)

    process_records(rows)

    assert rows == original_rows


def test_process_records_invariants() -> None:
    """Verify that both report invariants hold."""
    rows = [
        {"score": 80},
        {"score": 90},
        {"score": 20},
        {"score": -10},
        {"score": "abc"},
        {},
    ]

    report = process_records(rows)

    assert report["passed"] + report["failed"] == report["count"]
    assert report["count"] + report["skipped"] == len(rows)


def test_process_records_from_temporary_csv(tmp_path: Path) -> None:
    """Verify processor behaviour with records from a temporary CSV."""
    source = tmp_path / "scores.csv"
    source.write_text("name,score\nAman,80\nRiya,40\nDev,-5\n", encoding="utf-8")

    rows = load_records(source)
    report = process_records(rows)

    assert report == {
        "count": 2,
        "avg": 60.0,
        "passed": 2,
        "failed": 0,
        "skipped": 1,
    }
