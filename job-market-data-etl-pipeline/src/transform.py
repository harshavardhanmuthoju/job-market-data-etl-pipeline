"""Clean and transform raw job listings."""
import pandas as pd

REQUIRED_COLUMNS = [
    "job_id", "job_title", "company", "location", "country", "job_type",
    "experience_level", "skills", "salary_min_inr", "salary_max_inr",
    "posted_date", "job_url"
]

def transform_jobs(raw_df: pd.DataFrame) -> pd.DataFrame:
    df = raw_df.copy()
    missing_columns = [c for c in REQUIRED_COLUMNS if c not in df.columns]
    if missing_columns:
        raise ValueError(f"Missing required columns: {missing_columns}")

    # Standardize text fields
    text_cols = ["job_id", "job_title", "company", "location", "country",
                 "job_type", "experience_level", "skills", "job_url"]
    for col in text_cols:
        df[col] = df[col].fillna("").astype(str).str.strip()

    # Remove rows without a usable job ID and remove duplicate listings
    df = df[df["job_id"] != ""]
    df = df.drop_duplicates(subset=["job_id"], keep="first")

    # Convert numeric salary columns; invalid or missing values become null
    for col in ["salary_min_inr", "salary_max_inr"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # Ensure salary range is sensible. Keep unknown values as null.
    invalid_range = (
        df["salary_min_inr"].notna()
        & df["salary_max_inr"].notna()
        & (df["salary_min_inr"] > df["salary_max_inr"])
    )
    df.loc[invalid_range, ["salary_min_inr", "salary_max_inr"]] = None

    # Parse dates; invalid dates become null
    df["posted_date"] = pd.to_datetime(df["posted_date"], errors="coerce")

    # Create derived fields
    df["skill_count"] = df["skills"].apply(
        lambda value: len([s for s in value.split(";") if s.strip()])
    )
    df["salary_avg_inr"] = df[["salary_min_inr", "salary_max_inr"]].mean(axis=1)
    df["posted_year"] = df["posted_date"].dt.year.astype("Int64")
    df["posted_month"] = df["posted_date"].dt.month.astype("Int64")

    # Normalize common values
    df["job_type"] = df["job_type"].str.title()
    df["location"] = df["location"].str.title()
    df["country"] = df["country"].str.title()

    return df.reset_index(drop=True)

if __name__ == "__main__":
    from extract import extract_jobs
    cleaned = transform_jobs(extract_jobs())
    print(cleaned.head().to_string(index=False))
    print(f"\nClean rows: {len(cleaned)}")
