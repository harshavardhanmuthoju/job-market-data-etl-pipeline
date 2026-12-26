from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
RAW_DATA = PROJECT_ROOT / "data" / "raw" / "job_listings.csv"
PROCESSED_DATA = PROJECT_ROOT / "data" / "processed" / "cleaned_jobs.csv"
DATABASE_PATH = PROJECT_ROOT / "job_market.db"
REPORTS_DIR = PROJECT_ROOT / "reports"
LOGS_DIR = PROJECT_ROOT / "logs"
