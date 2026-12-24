"""Shared helpers for the RITM0394736 CSV analysis scripts."""

from pathlib import Path
from typing import Iterable, Optional

import pandas as pd


def read_dataset(path: str, required_columns: Iterable[str] = ()) -> pd.DataFrame:
    """Read the Voyager export without converting blank cells to the string ``nan``."""
    dataset = Path(path)
    frame = pd.read_csv(
        dataset,
        dtype=str,
        keep_default_na=False,
        encoding="utf-8-sig",
    )
    missing = sorted(set(required_columns) - set(frame.columns))
    if missing:
        raise ValueError(f"Missing required columns: {', '.join(missing)}")
    return frame


def clean_series(series: pd.Series) -> pd.Series:
    """Return string values with missing values normalized to empty strings."""
    return series.fillna("").astype(str).str.strip()


def blank_mask(series: pd.Series) -> pd.Series:
    """Identify empty or whitespace-only cells."""
    return clean_series(series).eq("")


def write_json(text: str, output: Optional[str]) -> None:
    """Print JSON and optionally retain the same result in a file."""
    print(text)
    if output:
        path = Path(output)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text + "\n", encoding="utf-8")
