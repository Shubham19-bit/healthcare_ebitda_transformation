# Healthcare EBITDA Margin Transformation

## Business Problem

A mid-sized hospital chain is experiencing pressure on operating profitability as labor, procurement, and overhead costs continue to rise while occupancy and patient throughput remain uneven across facilities. The company needs a data-driven view of which hospitals are underperforming, where EBITDA margin leakage is concentrated, and which operational and pricing levers can restore profitability.

This project simulates a consulting-style EBITDA improvement case for a multi-hospital network, using synthetic operating data and a driver-based financial model.

## Project Objective

- Model hospital-level P&L performance across revenue, utilization, and cost structure
- Benchmark hospitals on key efficiency and profitability indicators
- Quantify EBITDA margin gaps relative to the network benchmark
- Estimate the impact of operational improvement levers on EBITDA margin
- Produce an executive-ready summary with quantified improvement opportunities

## Methodology

1. Synthetic hospital data was generated for 8 facilities across revenue, patient volume, occupancy, staff costs, procurement, utilities, rent, and other operating expenses.
2. A hospital-level P&L model computed gross margin, operating cost, EBITDA, and EBITDA margin.
3. Benchmarking compared each hospital using revenue per patient, occupancy, staff cost intensity, procurement cost intensity, and EBITDA margin.
4. Improvement levers were modeled for better occupancy, procurement savings, staff productivity, and pricing/mix improvements.
5. A waterfall bridge translated baseline EBITDA into improved EBITDA under an implementation case.

## Key Results

The model highlights a meaningful EBITDA margin gap between top-performing and lower-performing hospitals. The highest value levers typically include occupancy optimization, procurement cost reduction, and productivity gains in the clinical and administrative workforce. On a network basis, a 150–250 bps improvement in EBITDA margin is achievable under a disciplined transformation program.

## Folder Structure

```text
healthcare_ebitda_transformation/
  README.md
  requirements.txt
  src/
    generate_data.py
    pnl_model.py
    benchmarking.py
    improvement_levers.py
    run_project.py
  outputs/
    hospital_financial_data.csv
    pnl_results.csv
    benchmark_results.csv
    improvement_opportunities.csv
    ebitda_bridge.csv
    executive_summary.md
```

## How to Run

```bash
cd healthcare_ebitda_transformation
python -m venv .venv
source .venv/bin/activate   # macOS/Linux
# or .\.venv\Scripts\Activate.ps1 on Windows PowerShell
pip install -r requirements.txt
python src/run_project.py
```

## Output Files

The project produces:

- hospital_financial_data.csv: underlying hospital operating assumptions
- pnl_results.csv: baseline P&L metrics by hospital
- benchmark_results.csv: benchmark comparison across hospitals
- improvement_opportunities.csv: potential value from each improvement lever
- ebitda_bridge.csv: waterfall view from baseline EBITDA to improved EBITDA
- executive_summary.md: strategy memo for leadership

## Resume Bullets

Healthcare EBITDA Margin Transformation | Python, Excel, Financial Analysis, Benchmarking 2025

- Built a driver-based hospital P&L model breaking EBITDA into revenue mix, occupancy, staff cost, procurement cost, and operating-expense levers.
- Benchmarked 6-8 hospitals across productivity, utilization, cost structure, and EBITDA margin to identify margin leakage and performance gaps.
- Simulated improvement levers across pricing, occupancy, procurement, and staff productivity, identifying a 150-250 bps EBITDA margin improvement opportunity.

## Executive Framing

This project is designed to emulate a strategy consulting engagement focused on EBITDA margin transformation. It combines financial analysis with operational levers to show where value can be created and what improvement path is realistic for a hospital network.
