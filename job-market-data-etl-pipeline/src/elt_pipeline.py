"""Run a simple ELT workflow using SQLite SQL transformations.

ELT order:
1. Extract source rows from CSV.
2. Load the raw rows into a raw_jobs table with minimal changes.
3. Transform inside SQLite into analytics_jobs using SQL.
"""
import sqlite3
import pandas as pd
from config import RAW_DATA, DATABASE_PATH
from extract import extract_jobs

def run_elt():
    raw_df = extract_jobs()
    DATABASE_PATH.parent.mkdir(parents=True, exist_ok=True)

    with sqlite3.connect(DATABASE_PATH) as conn:
        # LOAD first: retain the source data in a raw table.
        raw_df.to_sql("raw_jobs", conn, if_exists="replace", index=False)

        # TRANSFORM inside the database using SQL.
        conn.executescript("""
        DROP TABLE IF EXISTS analytics_jobs;

        CREATE TABLE analytics_jobs AS
        WITH ranked AS (
            SELECT *,
                   ROW_NUMBER() OVER (
                       PARTITION BY job_id ORDER BY posted_date DESC
                   ) AS row_num
            FROM raw_jobs
            WHERE job_id IS NOT NULL AND TRIM(job_id) <> ''
        )
        SELECT
            TRIM(job_id) AS job_id,
            TRIM(job_title) AS job_title,
            TRIM(company) AS company,
            TRIM(location) AS location,
            TRIM(country) AS country,
            TRIM(job_type) AS job_type,
            TRIM(experience_level) AS experience_level,
            TRIM(skills) AS skills,
            CAST(salary_min_inr AS REAL) AS salary_min_inr,
            CAST(salary_max_inr AS REAL) AS salary_max_inr,
            CASE
                WHEN salary_min_inr IS NOT NULL AND salary_max_inr IS NOT NULL
                     AND CAST(salary_min_inr AS REAL) <= CAST(salary_max_inr AS REAL)
                THEN (CAST(salary_min_inr AS REAL) + CAST(salary_max_inr AS REAL)) / 2.0
                ELSE NULL
            END AS salary_avg_inr,
            DATE(posted_date) AS posted_date,
            CASE WHEN skills IS NULL OR TRIM(skills) = '' THEN 0
                 ELSE LENGTH(skills) - LENGTH(REPLACE(skills, ';', '')) + 1
            END AS skill_count
        FROM ranked
        WHERE row_num = 1;
        """)
        count = conn.execute("SELECT COUNT(*) FROM analytics_jobs").fetchone()[0]

    print(f"ELT pipeline completed. {count} unique records in analytics_jobs.")
    return count

if __name__ == "__main__":
    run_elt()
