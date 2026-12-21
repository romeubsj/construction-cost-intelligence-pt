# Data notes

## `construction_costs_monthly.csv`

A manually structured snapshot of the monthly **Índice de Custos de Construção de Habitação Nova** for Portugal, with total, materials and labour index values and year-on-year/rolling-12-month rates. The values were transcribed from the table published in the GPEARI *Indicadores Mensais de Conjuntura — Novembro de 2026*, page 39 (printed page), which attributes the series to INE. The monthly observations included here run from April 2025 to September 2026.

Source: [GPEARI — Indicadores Mensais de Conjuntura, November 2026 (PDF)](https://www.gpeari.gov.pt/documents/35086/570487/Indicadores%2BMensais%2Bde%2BConjuntura-112026.pdf/daf1a4ca-b6a9-0adc-2082-3b1cf2654ef2?t=1796397348431)

## `latest_official_update.csv`

The INE's October 2026 year-on-year rates, published on 10 December 2026: total construction costs +7.5%, materials +7.7%, labour +7.3%. These values are kept separate from the historical index table because the cited GPEARI snapshot does not contain October index levels. This avoids mixing unmatched data vintages or inventing index values.

Source: [INE — official statistics portal](https://www.ine.pt/). Release headline: “Custos de construção de habitação nova aumentaram 7,5%”, published 10 December 2026.

## Important interpretation note

This indicator tracks cost changes in new housing construction. It is not a house sale price index and does not provide a construction cost per square metre. Historical values can be revised by INE, so this repository should be treated as a dated snapshot rather than a live official feed.
