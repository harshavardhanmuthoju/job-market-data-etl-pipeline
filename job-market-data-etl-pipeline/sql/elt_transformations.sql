-- Example SQL transformations for the ELT pipeline.
-- Run after loading source records into raw_jobs.

DROP TABLE IF EXISTS analytics_jobs;

CREATE TABLE analytics_jobs AS
SELECT
    TRIM(job_id) AS job_id,
    TRIM(job_title) AS job_title,
    TRIM(company) AS company,
    TRIM(location) AS location,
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
    DATE(posted_date) AS posted_date
FROM raw_jobs
WHERE job_id IS NOT NULL AND TRIM(job_id) <> ''
GROUP BY job_id;
