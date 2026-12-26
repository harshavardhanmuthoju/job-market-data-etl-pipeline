"""Extract raw job listing records from the source CSV."""
import pandas as pd
from config import RAW_DATA

def extract_jobs(path=RAW_DATA):
    if not path.exists():
        raise FileNotFoundError(f"Input file not found: {path}")
    df = pd.read_csv(path)
    print(f"Extracted {len(df)} rows from {path.name}")
    return df

if __name__ == "__main__":
    print(extract_jobs().head().to_string(index=False))
