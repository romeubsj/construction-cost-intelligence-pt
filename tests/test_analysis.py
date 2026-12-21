from pathlib import Path

import pandas as pd
import pytest

from src.analysis import add_indexed_growth, build_summary, load_construction_data

DATA = Path(__file__).resolve().parents[1] / "data" / "construction_costs_monthly.csv"


def test_load_monthly_data_has_expected_range_and_sorted_dates():
    data = load_construction_data(DATA)
    assert len(data) == 18
    assert data["date"].is_monotonic_increasing
    assert data["date"].iloc[0] == pd.Timestamp("2025-04-01")
    assert data["date"].iloc[-1] == pd.Timestamp("2026-09-01")


def test_summary_reports_latest_row():
    data = load_construction_data(DATA)
    summary = build_summary(data)
    assert summary["latest_month"] == "September 2026"
    assert summary["total_index"] == pytest.approx(135.7)
    assert summary["total_yoy_pct"] == pytest.approx(7.4)
    assert summary["materials_labor_gap_pp"] == pytest.approx(-0.5)


def test_add_indexed_growth_uses_first_selected_month_as_baseline():
    data = load_construction_data(DATA).tail(2)
    result = add_indexed_growth(data)
    assert result["total_change_since_start_pct"].iloc[0] == pytest.approx(0.0)
    expected = (135.7 / 134.6 - 1) * 100
    assert result["total_change_since_start_pct"].iloc[1] == pytest.approx(expected)


def test_duplicate_months_are_rejected(tmp_path):
    data = pd.read_csv(DATA)
    data = pd.concat([data, data.iloc[[0]]], ignore_index=True)
    duplicate_path = tmp_path / "duplicate.csv"
    data.to_csv(duplicate_path, index=False)
    with pytest.raises(ValueError, match="duplicate monthly dates"):
        load_construction_data(duplicate_path)
