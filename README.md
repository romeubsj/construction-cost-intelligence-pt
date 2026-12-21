# Construction Cost Intelligence — Portugal 🏗️

**A data analytics project combining civil engineering domain knowledge with Python, data visualization, and data quality checks.**

🌐 **[Open the live Streamlit dashboard](https://construction-cost-intelligence-pt-romeubsj.streamlit.app/)**

This project explores how the cost of building new homes in Portugal has changed over time, comparing the overall construction cost index with its two main components: materials and labour.

## Business questions

- How quickly have new-housing construction costs been increasing?
- Have material costs or labour costs been growing faster?
- How did the year-on-year growth rate evolve during the available monthly snapshot?
- What should a project manager watch when reviewing estimates and budgets?

## Key takeaways from the available sources

- In the September 2026 historical snapshot, the overall index reached **135.7** (base 2015 = 100), with year-on-year growth of **7.4%**.
- In September 2026, the year-on-year rate for materials was **7.2%**, compared with **7.7%** for labour.
- A later INE release for October 2026 reported year-on-year growth of **7.5%** in total construction costs, **7.7%** for materials, and **7.3%** for labour. This latest update is kept in a separate file because index levels for October were not included in the historical report snapshot used here.

These are descriptive findings, not a forecast and not evidence that construction costs directly determine house sale prices.

## Dashboard features

- Separate KPI cards for the latest official year-on-year update.
- Selectable date range for the historical index snapshot.
- Time-series charts for total, materials, and labour indices.
- Comparison of year-on-year percentage changes.
- Filtered-data preview and CSV download.
- Methodology notes that explain data coverage and avoid mixing data vintages.

## Tools

- Python
- Pandas
- Plotly Express
- Streamlit
- pytest

## Run locally

```bash
git clone https://github.com/romeubsj/construction-cost-intelligence-pt.git
cd construction-cost-intelligence-pt
python -m venv .venv
```

Activate the virtual environment, then install and run:

```bash
pip install -r requirements.txt
streamlit run app.py
```

Run the tests:

```bash
pytest
```

## Repository structure

```text
.
├── app.py
├── data/
│   ├── README.md
│   ├── construction_costs_monthly.csv
│   └── latest_official_update.csv
├── src/
│   └── analysis.py
├── tests/
│   └── test_analysis.py
├── requirements.txt
└── README.md
```

## Sources and limitations

- GPEARI, *Indicadores Mensais de Conjuntura — Novembro de 2026*, section VI.3.1, source series attributed to INE: [report PDF](https://www.gpeari.gov.pt/documents/35086/570487/Indicadores%2BMensais%2Bde%2BConjuntura-112026.pdf/daf1a4ca-b6a9-0adc-2082-3b1cf2654ef2?t=1796397348431).
- INE: [official statistics portal](https://www.ine.pt/).

The historical CSV is a manually transcribed snapshot for April 2025–September 2026 and may not reflect later revisions. October 2026 year-on-year rates are documented separately. The index is not a house price index and must not be interpreted as a price per square metre.

## Related projects

- [Vehicle Sales Data Explorer](https://github.com/romeubsj/vehicles-project)
- [Chicago Taxi Market Analysis — Zuber](https://github.com/romeubsj/zuber-chicago-analysis)
