"""Convenience runner: execute ETL, ELT, reports and charts."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))

from etl_pipeline import run_pipeline
from elt_pipeline import run_elt
from analyze import export_reports
from visualize import create_charts

if __name__ == "__main__":
    run_pipeline()
    run_elt()
    export_reports()
    create_charts()
    print("\nProject finished. Check job_market.db and the reports/ folder.")
