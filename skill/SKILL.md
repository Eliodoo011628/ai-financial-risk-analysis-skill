---
name: financial-risk-analysis
description: Analyze public industry research materials and corporate financial reports to produce business-opportunity and risk-oriented outputs. Use when Codex needs to turn public information, annual reports, 10-K filings, or financial statement data into concise industry primers, credit/risk diagnostics, opportunity maps, financial red-flag datasets, or Streamlit risk dashboards.
---

# Financial Risk Analysis

Use this skill to convert public company and industry information into practical business development and risk-control outputs.

## Core Workflow

1. Clarify the target
   - Industry primer: teach a non-specialist how the industry works.
   - Financial risk review: identify business opportunities and risk signals from financial statements.
   - Data product: export a clean CSV or Excel dataset for downstream analysis.
   - Dashboard: build a one-page interactive risk dashboard.

2. Extract source facts
   - Use annual reports, 10-K filings, financial statements, management discussion, risk factors, segment data, and public industry reports.
   - Keep source numbers auditable. Record units, periods, and source file names.
   - Do not include private customer information. Use public company data or anonymized indicators.

3. Analyze by business lens
   - Profit statement: revenue growth, gross margin, operating margin, net income, financial expenses, FX exposure.
   - Balance sheet: cash, receivables, inventory, debt, goodwill, fixed assets, construction in progress.
   - Cash flow: operating cash flow, investing cash flow, financing cash flow, capex, buybacks, debt repayment.
   - Segment/channel: geography, store/e-commerce, product category, customer concentration, supplier concentration.

4. Translate into opportunity and risk
   - Opportunity examples: FX management, cash management, supply-chain finance, payment acquiring, account system, capex support.
   - Risk examples: revenue slowdown, margin compression, inventory buildup, cash conversion decline, debt pressure, goodwill impairment, supplier concentration.
   - Write in plain language. Avoid finance jargon unless it directly improves decision quality.

5. Produce deliverables
   - Narrative memo or DOCX: concise, structured, readable by non-specialists.
   - CSV/XLSX: clean columns, typed numeric values, no merged cells in raw data.
   - Dashboard: Streamlit plus Plotly, with local CSV loading and robust fallbacks.

## Output Style

- Start with a clear conclusion.
- Use tables for repeated comparable findings.
- Keep risk wording specific: state the metric, movement, diagnosis, and action.
- Separate "business opportunity" from "risk warning".
- Prefer short, direct Chinese phrasing for business users.

## Recommended Dataset Schema

For a simple financial red-flag CSV:

```csv
metric,2024,2025,yoy_change,status,risk_msg
net_revenue,10588.1,11102.6,0.0486,正常,全球化仍在推进，中国大陆及海外增长强劲。
```

Field rules:

- `metric`: stable English identifier.
- `2024`, `2025`: numeric values, normally USD millions unless documented otherwise.
- `yoy_change`: decimal percentage, such as `0.0486` for 4.86%.
- `status`: one of `正常`, `黄灯`, `红灯`.
- `risk_msg`: concise Chinese diagnosis.

## Dashboard Rules

When building a Streamlit dashboard:

- Read local data with `pd.read_csv("financial_data.csv")`, but include fallback paths and fallback data.
- Display headline metrics with `st.metric`.
- Use Plotly `go.Bar` for core movements when Plotly is available.
- Use `st.error` for red risks and `st.warning` for yellow risks.
- Include a final business decision statement.
- Keep the app single-page, fast, and runnable with local CSV data.

## Repository Assets

This repo includes:

- `demo/app.py`: Streamlit risk dashboard demo.
- `data/financial_data.csv`: anonymized sample financial red-flag dataset.
- `scripts/`: reproducible builders used during case preparation.
- `examples/`: prompts for industry and financial analysis workflows.
