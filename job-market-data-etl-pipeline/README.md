# Job Market Data ETL & ELT Pipeline

A beginner-friendly data engineering portfolio project that processes job listing data, cleans it, stores it in SQLite, and creates reports about job titles, locations, job types, salaries, and in-demand skills.

> **Dataset note:** `data/raw/job_listings.csv` contains a small synthetic sample created for demonstration. It is not live job-market data and the example URLs are placeholders. Replace it with a real, legally obtained dataset before making real-world claims.

## Project goals

- Demonstrate an ETL pipeline using Python and Pandas.
- Demonstrate an ELT pipeline by loading raw records first and transforming them with SQL inside SQLite.
- Practice data cleaning, duplicate removal, type conversion, derived columns, SQL aggregation, and basic visualization.
- Produce CSV reports and charts that can be committed to GitHub.

## Tech stack

- Python 3.10+
- Pandas
- SQLite (included with Python)
- SQL
- Matplotlib
- Pytest

## Project structure

```text
job-market-data-etl-pipeline/
├── data/
│   ├── raw/job_listings.csv
│   └── processed/                 # generated cleaned CSV
├── src/
│   ├── config.py
│   ├── extract.py
│   ├── transform.py
│   ├── load.py
│   ├── etl_pipeline.py
│   ├── elt_pipeline.py
│   ├── analyze.py
│   └── visualize.py
├── sql/elt_transformations.sql
├── tests/test_transform.py
├── reports/                       # generated reports and charts
├── run_project.py
├── requirements.txt
└── README.md
```

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/job-market-data-etl-pipeline.git
cd job-market-data-etl-pipeline
```

### 2. Create and activate a virtual environment

Windows:

```bash
python -m venv .venv
.venv\Scripts\activate
```

macOS/Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

## Run the project

Run the complete workflow:

```bash
python run_project.py
```

This runs:

1. **ETL:** Read the CSV, clean and transform records with Pandas, then load them into the `cleaned_jobs` SQLite table.
2. **ELT:** Load the raw CSV rows into `raw_jobs`, then transform them with SQL into `analytics_jobs`.
3. **Analysis:** Export SQL-based reports to the `reports/` folder.
4. **Visualization:** Generate charts in the `reports/` folder.

You can also run individual stages:

```bash
python src/etl_pipeline.py
python src/elt_pipeline.py
python src/analyze.py
python src/visualize.py
```

## ETL vs ELT in this project

### ETL

- Extract: `src/extract.py` reads the source CSV.
- Transform: `src/transform.py` standardizes text, removes duplicate job IDs, converts salary/date fields, and derives average salary and skill count.
- Load: `src/load.py` saves the cleaned dataset to `cleaned_jobs` in SQLite and writes `data/processed/cleaned_jobs.csv`.

### ELT

- Extract: Read the source CSV.
- Load: Load the unmodified source rows into SQLite's `raw_jobs` table.
- Transform: Execute SQL transformations inside SQLite to create `analytics_jobs`.

## Data quality rules

- Rows without a job ID are excluded.
- Duplicate job IDs are reduced to one record.
- Invalid salary values become NULL.
- Salary ranges where minimum exceeds maximum are treated as unknown.
- Invalid dates become NULL.
- Text values are trimmed and common fields are standardized.

## Generated outputs

After running the project, look in `reports/` for:

- `jobs_by_title.csv`
- `jobs_by_location.csv`
- `jobs_by_type.csv`
- `average_salary_by_title.csv`
- `top_skills.csv`
- `jobs_by_location.png`
- `jobs_by_type.png`

The SQLite database `job_market.db` contains:

- `cleaned_jobs` — ETL output
- `raw_jobs` — raw ELT input
- `analytics_jobs` — SQL-transformed ELT output

## Run tests

```bash
pytest -q
```

## Example questions answered

- Which job titles appear most frequently in the sample?
- Which locations have the most listings?
- What job types are represented?
- What is the average listed salary by job title?
- Which skills occur most often in the sample?

## Future improvements

- Replace the sample CSV with a larger public dataset or a permitted job listings API.
- Add incremental loading based on job ID or posted date.
- Add automated data quality checks and pipeline scheduling.
- Store raw files in cloud object storage such as Amazon S3.
- Build an interactive dashboard.

## Important

This is a learning project. The included sample records are synthetic and too small to support conclusions about the actual job market. Do not describe the data as live or real-world scraped listings.
