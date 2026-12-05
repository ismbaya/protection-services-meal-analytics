"""02_run_sql.py - load clean data into SQLite, build views, export named query results."""
from pathlib import Path
import sql_runner

ROOT = Path(__file__).resolve().parents[1]
sql_runner.run(ROOT, "protection.db", {"beneficiaries": "beneficiaries_clean.csv"})
