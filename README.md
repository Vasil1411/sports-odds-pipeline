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
```

- **Backend / Pipeline:** Python, FastAPI, Uvicorn, SQL / Analytical Storage
- **Frontend:** React, TypeScript, Vite, Tailwind CSS
- **BI & Visualization:** Power BI Desktop (`.pbix`)

---

## Project Structure

```text
sports-odds-pipeline/
├── backend/                  # FastAPI application, data models, and API routes
├── pipeline/                 # ETL scripts for fetching odds, deduplicating snapshots, and settling results
├── frontend/                 # React + TypeScript + Tailwind CSS dashboard
│   ├── src/
│   │   ├── components/       # MatchesTable, LineMovementCard, PostMatchCard, Toolbar, etc.
│   │   ├── types/            # TypeScript interfaces (Match, TrendPoint, MovementRow, Result)
│   │   └── App.tsx           # Main state management and API orchestration
├── powerbi/                  # Power BI (.pbix) report files and analytical views
├── .env.example              # Environment variable template
└── README.md
```

---

## Getting Started

### Prerequisites

- **Python** 3.10+
- **Node.js** 18+ and **npm**
- **Power BI Desktop** (optional, for viewing `.pbix` reports)

### 1. Clone the Repository

```bash
git clone [https://github.com/Vasil1411/sports-odds-pipeline.git](https://github.com/Vasil1411/sports-odds-pipeline.git)
cd sports-odds-pipeline
```

### 2. Backend Setup (Python & FastAPI)

Create and activate a virtual environment, then install dependencies:

```bash
python -m venv .venv
# Windows (PowerShell):
.\.venv\Scripts\Activate.ps1
# macOS / Linux:
source .venv/bin/activate

pip install -r requirements.txt
```

Configure environment variables:

```bash
cp .env.example .env
# Edit .env and add your API keys and database connection settings
```

Start the FastAPI server:

```bash
uvicorn backend.main:app --reload --port 8000
```

The API will be available at `http://localhost:8000` (interactive docs at `http://localhost:8000/docs`).

### 3. Frontend Setup (React + Vite)

Open a new terminal window, navigate to the frontend directory, and start the dev server:

```bash
cd frontend
npm install
npm run dev
```

Open the local URL printed in the terminal (typically `http://localhost:5173`).

---

## Analytical Methodology & Calibration Notes

- **Outcome-Level Observations:** Calibration tables evaluate individual market outcomes (`1`, `X`, `2`) across settled fixtures. Each settled match contributes three outcome observations, which is why the overall baseline implied probability and realized hit rate converge near `33.33%`.
- **Sample Size Awareness:** High-odds (`5.00+`) and heavy-favorite (`< 1.50`) buckets naturally contain smaller sample sizes; deviations between implied and realized probabilities in sparse buckets should be interpreted alongside sample counts rather than as standalone predictive guarantees.
- **Timezone Handling:** All raw ingestion timestamps are stored in **UTC** and dynamically rendered in the user's local timezone on the client side.

---

## Roadmap

- [ ] Add closing line value (CLV) tracking per bookmaker
- [ ] Export filtered match movement snapshots to CSV/Parquet
- [ ] Automated scheduled pipeline runs via GitHub Actions / Cron
- [ ] Docker Compose setup for single-command deployment

---

## License

This project is open-source and available under the [MIT License](LICENSE).
