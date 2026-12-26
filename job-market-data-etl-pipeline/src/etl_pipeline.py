"""Run the complete ETL workflow: Extract -> Transform -> Load."""
import logging
from config import LOGS_DIR
from extract import extract_jobs
from transform import transform_jobs
from load import load_to_sqlite

def run_pipeline():
    LOGS_DIR.mkdir(parents=True, exist_ok=True)
    logging.basicConfig(
        filename=LOGS_DIR / "pipeline.log",
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s",
    )
    try:
        logging.info("ETL pipeline started")
        raw = extract_jobs()
        clean = transform_jobs(raw)
        load_to_sqlite(clean)
        logging.info("ETL pipeline completed: %s records loaded", len(clean))
        print("ETL pipeline completed successfully.")
        return clean
    except Exception:
        logging.exception("ETL pipeline failed")
        raise

if __name__ == "__main__":
    run_pipeline()
