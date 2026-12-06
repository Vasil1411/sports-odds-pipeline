# Sports Odds Pipeline & Market Analytics Dashboard

An end-to-end data engineering, analytics, and interactive web dashboard pipeline for tracking, calibrating, and analyzing pre-match football odds (`1X2` market) across European leagues and multiple bookmakers.

The project ingests time-series odds snapshots, computes consensus market movements and implied probabilities, reconciles post-match outcomes, and surfaces insights through both a **React + FastAPI web application** and **Power BI analytical reports**.

---

## Key Features

- **Automated Odds Ingestion & Snapshot Deduplication:** Collects timestamped `1X2` (`Home / Draw / Away`) odds across multiple bookmakers and filters redundant noise within short intervals.
- **Consensus Line Movement Tracking:** Aggregates market consensus opening vs. latest odds, calculates price deltas (`Odds Δ`) and implied probability shifts (`Prob. Δ`), and visualizes historical trajectories across fixed milestone checkpoints (`Start`, `Mid`, `Latest`).
- **Interactive Fixture Explorer:**
  - Filter fixtures by date and tournament (`sport_key`).
  - Switch seamlessly between **Decimal Odds** and **Implied Probability (%)** views.
  - Inspect individual bookmaker price movements by outcome role (`All`, `Home`, `Draw`, `Away`) or lock onto any historical snapshot directly from the chart.
  - Localized kickoff and snapshot timestamps automatically converted from UTC to local browser time.
- **Post-Match Settlement & Calibration Analytics:**
  - Reconciles final scores against closing consensus lines.
  - Evaluates model calibration across odds buckets (`< 1.50` up to `5.00+`), comparing market implied probabilities against actual realized hit rates, average goals, and `2+` goal blowout rates.
- **Business Intelligence Layer (Power BI):** Multi-page Power BI report analyzing bookmaker pricing behavior by league, team, outcome role, and calibration bucket.

---

## Architecture & Tech Stack

```text
┌──────────────────────┐      ┌──────────────────────────┐      ┌─────────────────────────┐
│   Odds Data Source   │ ───▶ │   ETL & Data Warehouse   │ ───▶ │   Power BI Reporting    │
│  (1X2 Market Pulls)  │      │ (Snapshots & Settlement) │      │ (Calibration & Margins) │
└──────────────────────┘      └────────────┬─────────────┘      └─────────────────────────┘
                                           │
                                           ▼
                              ┌──────────────────────────┐
                              │     FastAPI Backend      │
                              │  (REST API / Endpoints)  │
                              └────────────┬─────────────┘
                                           │
                                           ▼
                              ┌──────────────────────────┐
                              │  React + TypeScript UI   │
                              │ (Vite + Tailwind CSS)    │
                              └──────────────────────────┘
