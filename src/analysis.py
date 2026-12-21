"""Reusable data loading and summary helpers for the construction cost project."""
from __future__ import annotations

from pathlib import Path
from typing import Final

import pandas as pd

PROJECT_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
DEFAULT_DATA_PATH: Final[Path] = PROJECT_ROOT / "data" / "construction_costs_monthly.csv"
REQUIRED_COLUMNS: Final[set[str]] = {
    "date",
    "total_index",
    "total_yoy_pct",
    "total_rolling_12m_pct",
    "materials_index",
    "materials_yoy_pct",
    "materials_rolling_12m_pct",
    "labor_index",
    "labor_yoy_pct",
    "labor_rolling_12m_pct",
}


def load_construction_data(path: str | Path = DEFAULT_DATA_PATH) -> pd.DataFrame:
    """Load and validate monthly INE construction cost indicators."""
    data = pd.read_csv(path, parse_dates=["date"])
    missing = REQUIRED_COLUMNS.difference(data.columns)
    if missing:
        raise ValueError(f"Missing required columns: {', '.join(sorted(missing))}")
    if data.empty:
        raise ValueError("The construction cost dataset is empty.")
    if data["date"].isna().any():
        raise ValueError("The dataset contains invalid dates.")
    if data["date"].duplicated().any():
        raise ValueError("The dataset contains duplicate monthly dates.")
    data = data.sort_values("date").reset_index(drop=True)
    return data


def build_summary(data: pd.DataFrame) -> dict[str, float | str]:
    """Calculate selected indicators for the latest historical month."""
    if data.empty:
        raise ValueError("Cannot summarize an empty dataset.")
    latest = data.sort_values("date").iloc[-1]
    return {
        "latest_month": latest["date"].strftime("%B %Y"),
        "total_index": float(latest["total_index"]),
        "total_yoy_pct": float(latest["total_yoy_pct"]),
        "materials_yoy_pct": float(latest["materials_yoy_pct"]),
        "labor_yoy_pct": float(latest["labor_yoy_pct"]),
        "materials_labor_gap_pp": float(latest["materials_yoy_pct"] - latest["labor_yoy_pct"]),
    }


def add_indexed_growth(data: pd.DataFrame) -> pd.DataFrame:
    """Add cumulative change in the total cost index since the first visible month."""
    result = data.sort_values("date").copy()
    base_value = result["total_index"].iloc[0]
    if base_value == 0:
        raise ValueError("The starting total index cannot be zero.")
    result["total_change_since_start_pct"] = (result["total_index"] / base_value - 1) * 100
    return result
