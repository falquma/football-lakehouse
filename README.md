# Football Lakehouse

An end-to-end data engineering portfolio project: football data (StatsBomb event data + football-data.co.uk match results) pipelined through a medallion architecture, built to learn Databricks, PySpark, dbt, and Airflow hands-on.

**Status:** Phase 0 (foundations) complete. Actively in progress.

## Architecture

| Layer | Tool | Purpose |
|---|---|---|
| Ingest to Bronze | Python + Databricks Volumes/Delta | Raw landing, idempotent, immutable |
| Bronze to Silver | PySpark | Parsing nested JSON, dedupe, schema enforcement |
| Silver to Gold | dbt (dbt-databricks) | Dimensional modeling, tests, docs |
| Orchestration | Airflow | Scheduling, dependencies, retries |
| Platform | Databricks (Free Edition) | Unity Catalog, Delta Lake, SQL warehouse |
