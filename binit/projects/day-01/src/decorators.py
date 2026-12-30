"""Reusable decorators for application instrumentation."""

from collections.abc import Callable
from functools import wraps
from time import perf_counter
from typing import ParamSpec, TypeVar

P = ParamSpec("P")
R = TypeVar("R")


def timer(func: Callable[P, R]) -> Callable[P, R]:
    """Measure and display a function's execution time.

    Args:
        func: Function whose execution time is measured.

    Returns:
        A wrapped function preserving the original return value.
    """

    @wraps(func)
    def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
        start = perf_counter()

        try:
            return func(*args, **kwargs)
        finally:
            elapsed_ms = (perf_counter() - start) * 1000

            print(f"{func.__name__} executed in {elapsed_ms:.3f} ms")

    return wrapper
