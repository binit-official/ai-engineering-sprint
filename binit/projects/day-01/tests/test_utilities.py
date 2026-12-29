"""Automated tests for timing and streaming utilities."""

from pathlib import Path

import pytest

from src.decorators import timer
from src.generators import read_lines


def test_read_lines(tmp_path: Path) -> None:
    """Verify that file lines are yielded correctly."""
    path = tmp_path / "sample.txt"

    path.write_text(
        "first\nsecond\nthird",
        encoding="utf-8",
    )

    lines = read_lines(path)

    assert next(lines) == "first\n"
    assert list(lines) == ["second\n", "third"]

    with pytest.raises(StopIteration):
        next(lines)


def test_read_lines_empty_file(tmp_path: Path) -> None:
    """Verify streaming of an empty file."""
    path = tmp_path / "empty.txt"
    path.touch()

    assert list(read_lines(path)) == []


def test_read_lines_missing_file(tmp_path: Path) -> None:
    """Verify that missing-file errors occur during iteration."""
    lines = read_lines(tmp_path / "missing.txt")

    with pytest.raises(FileNotFoundError):
        next(lines)


def test_timer_preserves_result(
    capsys: pytest.CaptureFixture[str],
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Verify timing, metadata and original return behaviour."""
    ticks = iter([1.0, 1.125])

    monkeypatch.setattr(
        "src.decorators.perf_counter",
        lambda: next(ticks),
    )

    @timer
    def add(a: int, b: int) -> int:
        """Add two numbers."""
        return a + b

    assert add(10, b=20) == 30
    assert add.__name__ == "add"
    assert add.__doc__ == "Add two numbers."

    output = capsys.readouterr().out

    assert "add executed in 125.000 ms" in output


def test_timer_preserves_exception(
    capsys: pytest.CaptureFixture[str],
) -> None:
    """Verify that timing does not suppress exceptions."""

    @timer
    def fail() -> None:
        raise ValueError("Operation failed")

    with pytest.raises(ValueError, match="Operation failed"):
        fail()

    assert "fail executed in" in capsys.readouterr().out
