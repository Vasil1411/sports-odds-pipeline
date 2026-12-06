from datetime import datetime
from pathlib import Path
import duckdb

DB_PATH = Path("data/warehouse.duckdb")
OUT_DIR = Path("data/gold")

TABLES = [
    "mart_bookmaker_team_role",
    "mart_h2h_calibration_and_scores",
    "mart_h2h_league_role_summary",
    "mart_match_consensus_odds",
    "match_results",
]


def sync_gold_to_csv(db_path: Path = DB_PATH, out_dir: Path = OUT_DIR) -> None:
    if not db_path.exists():
        raise FileNotFoundError(f"Няма намерена база данни: {db_path.resolve()}")

    out_dir.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"[{stamp}] Синхронизация от {db_path} към {out_dir}...")

    con = duckdb.connect(str(db_path), read_only=True)
    try:
        existing_tables = {row[0] for row in con.execute("SHOW TABLES").fetchall()}
        for table in TABLES:
            if table not in existing_tables:
                print(f"  [SKIP] {table} (липсва в DuckDB)")
                continue

            df = con.execute(f"SELECT * FROM {table}").fetchdf()
            csv_path = out_dir / f"{table}.csv"
            df.to_csv(csv_path, index=False)

            extra = ""
            if "evaluated_rows" in df.columns:
                extra = f", sum(evaluated_rows)={df['evaluated_rows'].sum()}"

            print(f"  [OK]   {table} -> {csv_path} ({len(df)} реда{extra})")
    finally:
        con.close()


if __name__ == "__main__":
    sync_gold_to_csv()