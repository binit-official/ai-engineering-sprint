"""Memory-efficient file streaming utilities."""

from collections.abc import Iterator
from pathlib import Path


def read_lines(path: str | Path) -> Iterator[str]:
    """Yield lines from a text file without loading it entirely.

    Args:
        path: Path to the input text file.

    Yields:
        Individual lines, including newline characters
        when present.

    Raises:
        OSError: If the file cannot be opened or read.
    """
    with open(path, encoding="utf-8") as file:
        yield from file
