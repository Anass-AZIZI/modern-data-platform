# Modern Data Platform (Medallion Architecture)

[![CI](https://github.com/Anass-AZIZI/modern-data-platform/actions/workflows/ci.yml/badge.svg)](https://github.com/Anass-AZIZI/modern-data-platform/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/Python-3.11-3776AB?logo=python&logoColor=white)
![DuckDB](https://img.shields.io/badge/DuckDB-1.1-FFF000?logo=duckdb&logoColor=black)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16-4169E1?logo=postgresql&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-Compose-2496ED?logo=docker&logoColor=white)
![Terraform](https://img.shields.io/badge/Terraform-IaC-7B42BC?logo=terraform&logoColor=white)

An end-to-end **Modern Data Platform** implementing the **Medallion Architecture (Bronze → Silver → Gold)** with automated Python ingestion, Parquet/DuckDB lakehouse storage, PostgreSQL analytics serving, Terraform infrastructure-as-code, and GitHub Actions CI/CD.

---

## Architecture

```
  [Raw Sources] ──▶ [Bronze Layer] ──▶ [Silver Layer] ──▶ [Gold Layer]
   (API / CSV)       (Raw Parquet)      (Cleaned &         (Business KPIs
                                         Deduplicated)      & Star Schema)
                                                               │
                                                               ▼
                                                    [PostgreSQL / BI]
```

## Project Structure

```text
modern-data-platform/
├── .github/workflows/ci.yml   # Automated linting (ruff) & tests (pytest)
├── infra/terraform/           # Terraform IaC for local/cloud provisioning
├── src/
│   ├── bronze/ingest.py       # Raw data ingestion to Bronze Parquet
│   ├── silver/transform.py    # Cleaning, typing & deduplication
│   └── gold/aggregate.py      # Business KPIs & dimensional tables
├── tests/test_medallion.py    # End-to-end data quality & pipeline tests
├── docker-compose.yml         # Multi-service local stack
├── Dockerfile                 # Containerized pipeline runner
└── requirements.txt
```

---

## Quick Start

```bash
git clone https://github.com/Anass-AZIZI/modern-data-platform.git
cd modern-data-platform

# Run the full Medallion pipeline in Docker
docker compose up --build
```

### Run Tests Locally
```bash
pip install -r requirements.txt
pytest tests/ -v
```
