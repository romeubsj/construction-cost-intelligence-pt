"""Streamlit dashboard for monitoring Portuguese housing construction costs."""
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

from src.analysis import add_indexed_growth, build_summary, load_construction_data

ROOT = Path(__file__).resolve().parent
st.set_page_config(page_title="Construction Cost Intelligence | Portugal", page_icon="🏗️", layout="wide")

st.title("🏗️ Construction Cost Intelligence — Portugal")
st.caption("A data analytics case study on the evolution of new-housing construction costs in Portugal.")

try:
    full_data = load_construction_data()
except (OSError, ValueError, pd.errors.ParserError) as error:
    st.error(f"Could not load the project dataset: {error}")
    st.stop()

update_path = ROOT / "data" / "latest_official_update.csv"
latest_update = pd.read_csv(update_path).iloc[0]

with st.container(border=True):
    st.subheader("Latest official year-on-year update")
    st.caption(
        f"INE release published {latest_update['publication_date']} · reference month {latest_update['reference_month']}. "
        "This update is shown separately because the historical index snapshot below ends in September 2026."
    )
    metric_cols = st.columns(3)
    metric_cols[0].metric("Total construction costs", f"{latest_update['total_yoy_pct']:.1f}%")
    metric_cols[1].metric("Materials", f"{latest_update['materials_yoy_pct']:.1f}%")
    metric_cols[2].metric("Labour", f"{latest_update['labor_yoy_pct']:.1f}%")

st.divider()
st.subheader("Explore the monthly index history")
min_date = full_data["date"].min().date()
max_date = full_data["date"].max().date()
selected_range = st.date_input(
    "Date range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date,
)
if isinstance(selected_range, tuple) and len(selected_range) == 2:
    start_date, end_date = selected_range
else:
    start_date, end_date = min_date, max_date

filtered = full_data.loc[
    full_data["date"].between(pd.Timestamp(start_date), pd.Timestamp(end_date))
].copy()
if filtered.empty:
    st.warning("No observations are available for this date range. Select a wider range.")
    st.stop()

summary = build_summary(filtered)
kpi_cols = st.columns(4)
kpi_cols[0].metric("Latest month in selection", summary["latest_month"])
kpi_cols[1].metric("Total cost index", f"{summary['total_index']:.1f}", help="Index base: 2015 = 100")
kpi_cols[2].metric("Total costs YoY", f"{summary['total_yoy_pct']:.1f}%")
kpi_cols[3].metric("Materials vs. labour YoY", f"{summary['materials_labor_gap_pp']:+.1f} pp")

indexed = add_indexed_growth(filtered)
long_index = indexed.melt(
    id_vars="date",
    value_vars=["total_index", "materials_index", "labor_index"],
    var_name="component",
    value_name="index_value",
)
component_labels = {
    "total_index": "Total",
    "materials_index": "Materials",
    "labor_index": "Labour",
}
long_index["component"] = long_index["component"].map(component_labels)

chart_left, chart_right = st.columns(2)
with chart_left:
    st.markdown("#### Cost indices")
    index_fig = px.line(
        long_index,
        x="date",
        y="index_value",
        color="component",
        markers=True,
        labels={"date": "Month", "index_value": "Index (2015 = 100)", "component": "Component"},
    )
    index_fig.update_layout(legend_title_text="", margin=dict(l=10, r=10, t=15, b=10))
    st.plotly_chart(index_fig, use_container_width=True)
with chart_right:
    st.markdown("#### Year-on-year change")
    long_yoy = filtered.melt(
        id_vars="date",
        value_vars=["total_yoy_pct", "materials_yoy_pct", "labor_yoy_pct"],
        var_name="component",
        value_name="growth_pct",
    )
    yoy_labels = {
        "total_yoy_pct": "Total",
        "materials_yoy_pct": "Materials",
        "labor_yoy_pct": "Labour",
    }
    long_yoy["component"] = long_yoy["component"].map(yoy_labels)
    yoy_fig = px.line(
        long_yoy,
        x="date",
        y="growth_pct",
        color="component",
        markers=True,
        labels={"date": "Month", "growth_pct": "Year-on-year change (%)", "component": "Component"},
    )
    yoy_fig.update_layout(legend_title_text="", margin=dict(l=10, r=10, t=15, b=10))
    st.plotly_chart(yoy_fig, use_container_width=True)

st.markdown("#### Monthly observations")
pretty_data = filtered.rename(
    columns={
        "date": "Month",
        "total_index": "Total index",
        "total_yoy_pct": "Total YoY (%)",
        "total_rolling_12m_pct": "Total rolling 12m (%)",
        "materials_index": "Materials index",
        "materials_yoy_pct": "Materials YoY (%)",
        "materials_rolling_12m_pct": "Materials rolling 12m (%)",
        "labor_index": "Labour index",
        "labor_yoy_pct": "Labour YoY (%)",
        "labor_rolling_12m_pct": "Labour rolling 12m (%)",
    }
)
st.dataframe(pretty_data, use_container_width=True, hide_index=True)
csv = filtered.to_csv(index=False).encode("utf-8")
st.download_button("Download filtered observations (CSV)", data=csv, file_name="construction_costs_filtered.csv", mime="text/csv")

with st.expander("Methodology and data notes"):
    st.write(
        "The index measures the evolution of costs for new housing construction; it is not a house-sale price index "
        "or a cost per square metre. The historical table was transcribed from the GPEARI monthly economic indicators "
        "report and attributes the series to INE. Values shown are a published snapshot, so future INE revisions may differ. "
        "The October 2026 year-on-year rates are displayed separately from the index chart because the cited historical "
        "snapshot contains monthly index levels through September 2026."
    )
    st.markdown("Sources: [GPEARI — Monthly Economic Indicators, November 2026](https://www.gpeari.gov.pt/documents/35086/570487/Indicadores%2BMensais%2Bde%2BConjuntura-112026.pdf/daf1a4ca-b6a9-0adc-2082-3b1cf2654ef2?t=1796397348431) · [INE](https://www.ine.pt/)")
