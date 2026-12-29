"""Validate student marks and generate statistical reports."""

from typing import TypedDict


class ProcessorReport(TypedDict):
    """Summary statistics for processed student records."""

    count: int
    avg: float | None
    passed: int
    failed: int
    skipped: int


def parse_score(value: object) -> float | None:
    """Convert a raw value into a valid numerical score.

    Args:
        value: Raw score received from an input record.

    Returns:
        A float between 0 and 100, inclusive, or None
        if the value is invalid.

    Notes:
        Numeric strings are accepted.
        Booleans, NaN, infinity and out-of-range
        values are rejected.
    """
    if isinstance(value, bool):
        return None

    if not isinstance(value, (int, float, str)):
        return None

    try:
        score = float(value)
    except (ValueError, OverflowError):
        return None

    if not 0 <= score <= 100:
        return None

    return score


def process_records(
    rows: list[dict[str, object]],
    *,
    min_score: float = 40.0,
) -> ProcessorReport:
    """Validate student records and calculate summary statistics.

    Args:
        rows: Student records containing raw score values.
        min_score: Inclusive passing threshold between 0 and 100.

    Returns:
        A report containing valid count, average, passed,
        failed and skipped record counts.

        The average is None when no valid scores exist.

    Raises:
        ValueError: If the passing threshold is invalid.

    Notes:
        Invalid records are skipped.
        The original input records are not modified.
    """

    if (
        isinstance(min_score, bool)
        or not isinstance(min_score, (int, float))
        or not 0 <= min_score <= 100
    ):
        raise ValueError("Minimum score must be between 0 and 100.")

    valid_scores = [score for row in rows if (score := parse_score(row.get("score"))) is not None]

    count = len(valid_scores)

    average = sum(valid_scores) / count if count else None

    passed = sum(score >= min_score for score in valid_scores)

    failed = count - passed

    skipped = len(rows) - count

    return {
        "count": count,
        "avg": average,
        "passed": passed,
        "failed": failed,
        "skipped": skipped,
    }
