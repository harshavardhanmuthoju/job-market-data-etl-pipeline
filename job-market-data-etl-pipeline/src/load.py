"""Load transformed records into SQLite (ETL destination)."""
import sqlite3
import pandas as pd
from config import DATABASE_PATH, PROCESSED_DATA

def load_to_sqlite(df: pd.DataFrame, db_path=DATABASE_PATH, table_name="cleaned_jobs"):
    db_path.parent.mkdir(parents=True, exist_ok=True)
    # Store a CSV copy of the transformed data for inspection
    PROCESSED_DATA.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(PROCESSED_DATA, index=False)

    with sqlite3.connect(db_path) as conn:
        df.to_sql(table_name, conn, if_exists="replace", index=False)
    print(f"Loaded {len(df)} rows into {db_path.name}:{table_name}")

if __name__ == "__main__":
    from extract import extract_jobs
    from transform import transform_jobs
    load_to_sqlite(transform_jobs(extract_jobs()))
