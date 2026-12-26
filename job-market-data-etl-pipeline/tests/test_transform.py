import sys
from pathlib import Path
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from transform import transform_jobs

def test_transform_removes_duplicate_job_ids():
    data = pd.DataFrame([
        {"job_id":"A1","job_title":"Analyst","company":"Co","location":"hyderabad",
         "country":"india","job_type":"full-time","experience_level":"Fresher",
         "skills":"Python; SQL","salary_min_inr":300000,"salary_max_inr":500000,
         "posted_date":"2026-01-01","job_url":"https://example.com/1"},
        {"job_id":"A1","job_title":"Analyst","company":"Co","location":"hyderabad",
         "country":"india","job_type":"full-time","experience_level":"Fresher",
         "skills":"Python; SQL","salary_min_inr":300000,"salary_max_inr":500000,
         "posted_date":"2026-01-01","job_url":"https://example.com/1"},
    ])
    result = transform_jobs(data)
    assert len(result) == 1
    assert result.iloc[0]["location"] == "Hyderabad"
    assert result.iloc[0]["skill_count"] == 2
