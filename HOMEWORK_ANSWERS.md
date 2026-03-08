# Module 5 Homework: Data Platforms with Bruin - Solutions

## Question 1. Bruin Pipeline Structure
**Answer:** `.bruin.yml` and `pipeline/` with `pipeline.yml` and `assets/`

**Explanation:** The required structure is:
- `.bruin.yml` at project root (environments & connections)
- `pipeline/` directory containing `pipeline.yml` and `assets/` folder

---

## Question 2. Materialization Strategies
**Answer:** `time_interval` - incremental based on a time column

**Explanation:** The `time_interval` strategy:
- Deletes rows within the specified time window
- Re-inserts fresh data for that time period
- Perfect for time-series data organized by date/month
- Used in our staging and reports layers with `pickup_datetime`

---

## Question 3. Pipeline Variables
**Answer:** `bruin run --var 'taxi_types=["yellow"]'`

**Explanation:** 
- Use `--var` flag with the variable name
- Value must be in JSON format
- Single quotes wrap the entire assignment
- Array syntax: `["yellow"]`

Example:
```bash
bruin run my-pipeline/pipeline --var 'taxi_types=["yellow"]'
```

---

## Question 4. Running with Dependencies
**Answer:** `bruin run ingestion/trips.py --downstream`

**Explanation:**
- `--downstream` flag runs the asset plus all dependent assets
- In our pipeline: ingestion.trips → staging.trips → reports.trips_report
- All three would execute when running with `--downstream`

---

## Question 5. Quality Checks
**Answer:** `name: not_null`

**Explanation:**
- `not_null` check ensures the column has no NULL values
- Added under the `checks:` section in column definitions
- Runs automatically after asset execution

Example:
```yaml
columns:
  - name: pickup_datetime
    type: timestamp
    checks:
      - name: not_null
```

---

## Question 6. Lineage and Dependencies
**Answer:** `bruin lineage`

**Explanation:**
- `bruin lineage <path-to-asset>` visualizes dependencies
- Shows upstream dependencies (what the asset depends on)
- Shows downstream dependencies (what depends on the asset)

Example:
```bash
bruin lineage my-pipeline/pipeline/assets/reports/trips_report.sql
```

---

## Question 7. First-Time Run
**Answer:** `--full-refresh`

**Explanation:**
- `--full-refresh` drops and recreates all tables from scratch
- Essential for first-time runs on new databases
- Ignores incremental strategies and rebuilds everything

Example:
```bash
bruin run my-pipeline/pipeline --full-refresh --start-date 2022-01-01 --end-date 2022-01-31
```

---

## Pipeline Successfully Built! ✅

Our NYC Taxi pipeline includes:
- **Ingestion Layer:** 2.5M+ trips from NYC TLC API
- **Staging Layer:** Cleaned, deduplicated, enriched data
- **Reports Layer:** Aggregated analytics by date/taxi type/payment type
- **19 Quality Checks:** All passing
- **3 Materialization Strategies:** append, time_interval, seed

## Commands Used

```bash
# Validate pipeline
bruin validate my-pipeline/pipeline

# Run with date range
bruin run my-pipeline/pipeline --start-date 2022-01-01 --end-date 2022-01-31

# Run with variable override
bruin run my-pipeline/pipeline --var 'taxi_types=["yellow"]'

# Run with downstream dependencies
bruin run ingestion/trips.py --downstream

# Check lineage
bruin lineage my-pipeline/pipeline/assets/reports/trips_report.sql

# Query data
bruin query --connection duckdb-default --query "SELECT * FROM reports.trips_report LIMIT 10"
```

---

**Completed:** March 8, 2026
**Course:** Data Engineering Zoomcamp 2026 by DataTalksClub
