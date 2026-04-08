"""Utility functions for the data pipeline."""

import logging
import time
from contextlib import contextmanager
from datetime import datetime
from functools import wraps
from pathlib import Path
from typing import Generator, Iterator

import pandas as pd


def setup_logging(level: str = "INFO") -> logging.Logger:
    """Configure and return a logger with console output.

    Args:
        level: Logging level string (DEBUG, INFO, WARNING, ERROR, CRITICAL).

    Returns:
        A configured Logger instance.
    """
    numeric_level = getattr(logging, level.upper(), logging.INFO)
    logger = logging.getLogger("data_pipeline")
    logger.setLevel(numeric_level)

    if not logger.handlers:
        handler = logging.StreamHandler()
        handler.setLevel(numeric_level)
        formatter = logging.Formatter(
            "%(asctime)s [%(levelname)s] %(name)s - %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
        )
        handler.setFormatter(formatter)
        logger.addHandler(handler)

    return logger


def retry(max_attempts: int = 3, delay: float = 1.0):
    """Decorator that retries a function on exception.

    Args:
        max_attempts: Maximum number of attempts before giving up.
        delay: Seconds to wait between retries.

    Returns:
        A decorator function.
    """

    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            last_exception = None
            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as exc:
                    last_exception = exc
                    logging.warning(
                        "Attempt %d/%d for %s failed: %s",
                        attempt,
                        max_attempts,
                        func.__name__,
                        exc,
                    )
                    if attempt < max_attempts:
                        time.sleep(delay)
            raise last_exception

        return wrapper

    return decorator


@contextmanager
def timer(label: str = "Operation") -> Generator[None, None, None]:
    """Context manager that logs elapsed wall-clock time.

    Args:
        label: A descriptive label printed alongside the timing result.
    """
    start = time.perf_counter()
    yield
    elapsed = time.perf_counter() - start
    logging.info("%s completed in %.3f seconds", label, elapsed)


def chunk_dataframe(df: pd.DataFrame, chunk_size: int) -> Iterator[pd.DataFrame]:
    """Yield successive chunks of a DataFrame.

    Args:
        df: The DataFrame to split.
        chunk_size: Number of rows per chunk.

    Yields:
        DataFrame slices of at most chunk_size rows.
    """
    for start in range(0, len(df), chunk_size):
        yield df.iloc[start : start + chunk_size]


def validate_path(path: str) -> Path:
    """Validate that a path exists and return it as a Path object.

    Args:
        path: Filesystem path string.

    Returns:
        A resolved Path object.

    Raises:
        FileNotFoundError: If the path does not exist.
    """
    p = Path(path).resolve()
    if not p.exists():
        raise FileNotFoundError(f"Path does not exist: {p}")
    return p


def format_bytes(num_bytes: int) -> str:
    """Format a byte count into a human-readable string.

    Args:
        num_bytes: Number of bytes.

    Returns:
        A formatted string like '1.23 MB'.
    """
    for unit in ("B", "KB", "MB", "GB", "TB"):
        if abs(num_bytes) < 1024.0:
            return f"{num_bytes:.2f} {unit}"
        num_bytes /= 1024.0
    return f"{num_bytes:.2f} PB"


def parse_date(date_str: str) -> datetime:
    """Parse a date string using common formats.

    Tries ISO-8601, then common US and European date formats.

    Args:
        date_str: The date string to parse.

    Returns:
        A datetime object.

    Raises:
        ValueError: If none of the known formats match.
    """
    formats = [
        "%Y-%m-%dT%H:%M:%S",
        "%Y-%m-%d %H:%M:%S",
        "%Y-%m-%d",
        "%m/%d/%Y",
        "%d/%m/%Y",
        "%B %d, %Y",
    ]
    for fmt in formats:
        try:
            return datetime.strptime(date_str, fmt)
        except ValueError:
            continue
    raise ValueError(f"Unable to parse date string: {date_str}")
