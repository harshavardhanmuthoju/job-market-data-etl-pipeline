"""Run useful SQL analysis queries and export report CSV files."""
import sqlite3
import pandas as pd
from config import DATABASE_PATH, REPORTS_DIR

QUERIES = {
    "jobs_by_title": """
        SELECT job_title, COUNT(*) AS job_count
        FROM cleaned_jobs GROUP BY job_title
        ORDER BY job_count DESC, job_title;
    """,
    "jobs_by_location": """
        SELECT location, COUNT(*) AS job_count
        FROM cleaned_jobs GROUP BY location
        ORDER BY job_count DESC, location;
    """,
    "jobs_by_type": """
        SELECT job_type, COUNT(*) AS job_count
        FROM cleaned_jobs GROUP BY job_type
        ORDER BY job_count DESC;
    """,
    "average_salary_by_title": """
        SELECT job_title, ROUND(AVG(salary_avg_inr), 0) AS average_salary_inr
        FROM cleaned_jobs
        WHERE salary_avg_inr IS NOT NULL AND salary_avg_inr > 0
        GROUP BY job_title
        ORDER BY average_salary_inr DESC;
    """,
    "top_skills": """
        SELECT TRIM(value) AS skill, COUNT(*) AS demand_count
        FROM cleaned_jobs,
             json_each(
                 '["' || REPLACE(REPLACE(COALESCE(skills, ''), '"', ''),
                                  ';', '","') || '"]'
             )
        WHERE TRIM(value) <> ''
        GROUP BY TRIM(value)
        ORDER BY demand_count DESC, skill
        LIMIT 15;
    """
}

def export_reports():
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(DATABASE_PATH) as conn:
        for name, query in QUERIES.items():
            try:
                report = pd.read_sql_query(query, conn)
            except Exception:
                # Portable fallback for top skills, avoiding JSON extension dependency.
                if name != "top_skills":
                    raise
                jobs = pd.read_sql_query("SELECT skills FROM cleaned_jobs", conn)
                from collections import Counter
                counts = Counter()
                for value in jobs["skills"].fillna(""):
                    counts.update(s.strip() for s in value.split(";") if s.strip())
                report = pd.DataFrame(counts.most_common(15), columns=["skill", "demand_count"])
            report.to_csv(REPORTS_DIR / f"{name}.csv", index=False)
            print(f"Created reports/{name}.csv")
    print("All reports exported.")

if __name__ == "__main__":
    export_reports()
