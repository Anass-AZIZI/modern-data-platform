from pathlib import Path
import duckdb


def ingest_bronze(base_dir: Path = Path("data")) -> Path:
    bronze_dir = base_dir / "bronze"
    bronze_dir.mkdir(parents=True, exist_ok=True)
    out_path = bronze_dir / "raw_transactions.parquet"

    con = duckdb.connect()
    con.execute(
        """
        COPY (
            SELECT 1 AS tx_id, '2026-11-01' AS tx_date, 'electronics' AS category, 250.0 AS amount
            UNION ALL
            SELECT 1 AS tx_id, '2026-11-01' AS tx_date, 'electronics' AS category, 250.0 AS amount
            UNION ALL
            SELECT 2 AS tx_id, '2026-11-02' AS tx_date, 'books' AS category, 45.0 AS amount
            UNION ALL
            SELECT 3 AS tx_id, '2026-11-02' AS tx_date, 'electronics' AS category, 120.0 AS amount
        ) TO ? (FORMAT PARQUET)
        """,
        [str(out_path)],
    )
    return out_path
