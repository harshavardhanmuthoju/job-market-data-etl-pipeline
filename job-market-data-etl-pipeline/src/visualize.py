"""Create simple charts from the processed SQLite table."""
import sqlite3
import matplotlib.pyplot as plt
import pandas as pd
from config import DATABASE_PATH, REPORTS_DIR

def create_charts():
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(DATABASE_PATH) as conn:
        locations = pd.read_sql_query("""
            SELECT location, COUNT(*) AS jobs
            FROM cleaned_jobs GROUP BY location ORDER BY jobs DESC
        """, conn)
        types = pd.read_sql_query("""
            SELECT job_type, COUNT(*) AS jobs
            FROM cleaned_jobs GROUP BY job_type ORDER BY jobs DESC
        """, conn)

    if not locations.empty:
        locations.plot(kind="bar", x="location", y="jobs", legend=False,
                       title="Job Listings by Location", rot=30)
        plt.ylabel("Number of jobs")
        plt.tight_layout()
        plt.savefig(REPORTS_DIR / "jobs_by_location.png")
        plt.close()

    if not types.empty:
        types.plot(kind="pie", y="jobs", labels=types["job_type"],
                   autopct="%1.1f%%", legend=False,
                   title="Job Listings by Job Type")
        plt.ylabel("")
        plt.tight_layout()
        plt.savefig(REPORTS_DIR / "jobs_by_type.png")
        plt.close()

    print("Charts saved in reports/")

if __name__ == "__main__":
    create_charts()
