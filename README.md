# Data Engineering Zoomcamp 2026 - Week 5 Homework
## Data Platforms with Bruin

This repository contains my completed homework for Module 5 of the Data Engineering Zoomcamp by DataTalksClub.

## 🎯 Project Overview

Built a complete end-to-end NYC Taxi data pipeline using Bruin, featuring:

- **Ingestion Layer**: Python asset fetching 2.5M+ NYC taxi trips from TLC public API
- **Staging Layer**: SQL transformations with deduplication and data enrichment
- **Reports Layer**: Aggregated analytics by date, taxi type, and payment type
- **19 Quality Checks**: All passing successfully
- **Incremental Processing**: Using time_interval materialization strategy

## 📊 Pipeline Architecture

```
ingestion.payment_lookup (CSV seed)
ingestion.trips (Python) → staging.trips (SQL) → reports.trips_report (SQL)
```

## 🚀 How to Run

### Prerequisites
- Bruin CLI installed
- Python 3.11+

### Setup

1. Navigate to the pipeline directory:
```bash
cd bruin/my-pipeline
```

2. Validate the pipeline:
```bash
bruin validate pipeline
```

3. Run the pipeline (for January 2022):
```bash
bruin run pipeline --start-date 2022-01-01 --end-date 2022-01-31 --full-refresh
```

### Query the Results

```bash
# Using Bruin query command
bruin query --connection duckdb-default --query "SELECT * FROM reports.trips_report LIMIT 10"

# Or open DuckDB directly
duckdb duckdb.db
```

## 📝 Homework Answers

All homework questions and answers are documented in [`HOMEWORK_ANSWERS.md`](HOMEWORK_ANSWERS.md).

**Quick Summary:**
1. ✅ Pipeline Structure: `.bruin.yml` and `pipeline/` with `pipeline.yml` and `assets/`
2. ✅ Materialization Strategy: `time_interval`
3. ✅ Override Variables: `--var 'taxi_types=["yellow"]'`
4. ✅ Run with Dependencies: `--downstream`
5. ✅ Quality Check: `not_null`
6. ✅ Lineage Command: `bruin lineage`
7. ✅ First-Time Run: `--full-refresh`

## 📁 Project Structure

```
bruin/
├── .bruin.yml              # Environment & connection configuration
└── my-pipeline/
    └── pipeline/
        ├── pipeline.yml    # Pipeline configuration
        └── assets/
            ├── ingestion/
            │   ├── trips.py              # Python ingestion asset
            │   ├── payment_lookup.asset.yml
            │   ├── payment_lookup.csv
            │   └── requirements.txt
            ├── staging/
            │   └── trips.sql             # Deduplication & enrichment
            └── reports/
                └── trips_report.sql       # Aggregated analytics
```

## 🔍 Key Features

- **Time-based Incremental Processing**: Using `time_interval` strategy with `pickup_datetime`
- **Deduplication**: ROW_NUMBER() window function on composite keys
- **Data Enrichment**: LEFT JOIN with payment lookup table
- **Data Quality**: 19 automated quality checks including not_null, non_negative, positive
- **Pipeline Variables**: Configurable taxi types (yellow, green)
- **Flexible Date Ranges**: Run for any date range using --start-date and --end-date

## 📈 Results

Successfully processed:
- **2,526,426 trips** for January 2022
- **2,463,931 yellow taxi trips**
- **62,495 green taxi trips**
- All quality checks passed ✅

## 🛠️ Technologies Used

- **Bruin**: Data platform and orchestration
- **DuckDB**: Local analytical database
- **Python 3.11**: Data ingestion
- **SQL**: Data transformation and aggregation
- **Pandas**: Data processing
- **PyArrow**: Parquet file handling

## 📚 Course Information

**Course**: [Data Engineering Zoomcamp 2026](https://github.com/DataTalksClub/data-engineering-zoomcamp/)  
**Module**: 5 - Data Platforms with Bruin  
**Organization**: [DataTalksClub](https://datatalks.club/)

---

**Completed**: March 8, 2026  
**Author**: Mayur Nawal