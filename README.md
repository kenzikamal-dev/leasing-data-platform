# 🏢 Enterprise Leasing Finance Data Platform

[![Python](https://img.shields.io/badge/python-3.11%2B-blue.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

## 📌 Project Overview

This project is an **end‑to‑end data pipeline** for a leasing finance company. It ingests data from **5 different departments** (CRM, Leasing Ops, Credit Agency, Bank Funding, AML Compliance), cleans and validates it, then builds a **Medallion (Bronze → Silver → Gold)** data lakehouse – all in **pure Python** using **DuckDB**, **Pandas**, and **Streamlit**.

### Key Features
- **🥉 Bronze layer**: Raw data preserved as Parquet with ingestion metadata (`_ingested_at`, `_source_system`).
- **🥈 Silver layer**: Deduplication, null handling, date standardisation, and data quality checks.
- **🥇 Gold layer**: Star schema (dimensions + facts) optimized for analytics.
- **📊 Streamlit dashboard**: Live KPIs, revenue breakdown by vehicle make, risk monitoring, and recent transactions.
- **⚙️ Orchestration**: Single `run_pipeline.py` script with CLI argument for backfills (`--date`).
- **🧪 CI/CD**: GitHub Actions runs linting and tests on every push.

---

## 🧰 Tech Stack

| Component       | Technology |
|-----------------|------------|
| Language        | Python 3.11+ |
| Data Processing | Pandas, DuckDB |
| Data Quality    | Pandera |
| Storage         | Parquet (local) |
| Dashboard       | Streamlit |
| Mock Data       | Faker |
| Orchestration   | Python CLI script |
| CI/CD           | GitHub Actions |

---

## 📊 Architecture

