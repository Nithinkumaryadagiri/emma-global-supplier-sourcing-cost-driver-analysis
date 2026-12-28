# Global Supplier Sourcing and Cost Driver Analysis

Synthetic learning project built in December 2026 to practise Emma The Sleep Company Supply and Procurement Intern themes. All data are synthetic and generated in code. This is not Emma, client or production work, and it does not claim procurement employment experience.

## Purpose
Compares synthetic suppliers across regions on landed cost, lead time, quality and capacity, models cost drivers, and flags quotations above market benchmarks for renegotiation.

## Technologies
Python, Excel, Supplier Benchmarking, Cost Analysis, Sourcing Markets

## Architecture
```mermaid
flowchart LR
    A[Synthetic data generation] --> B[Validation and cleaning]
    B --> C[Procurement analysis logic]
    C --> D[Scores, KPIs and scenarios]
    D --> E[Decision output for review]
    C --> F[Unit tests]
```

## Run
```bash
python3 main.py
python3 -m unittest -v
```

## Design notes
- Deterministic synthetic data with fixed seeds, so results are reproducible.
- Pure Python standard library, no external data, credentials or supplier information needed.
- Outputs are printed as JSON for review in Excel, Power BI or Tableau workflows where relevant.
- Assumptions, limitations and extension steps are documented in ARCHITECTURE.md.

## What this demonstrates
Applying data analysis, Excel thinking, dashboard KPI design and AI automation evaluation to strategic procurement, supplier sourcing, cost saving, product implementation and supply chain risk questions.
