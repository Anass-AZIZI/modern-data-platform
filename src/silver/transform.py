from pathlib import Path
import duckdb


def transform_silver(bronze_path: Path, base_dir: Path = Path("data")) -> Path:
    silver_dir = base_dir / "silver"
    silver_dir.mkdir(parents=True, exist_ok=True)
    out_path = silver_dir / "clean_transactions.parquet"

    con = duckdb.connect()
    con.execute(
        """
        COPY (
            SELECT DISTINCT
                tx_id,
                CAST(tx_date AS DATE) AS tx_date,
                LOWER(TRIM(category)) AS category,
                CAST(amount AS DOUBLE) AS amount
            FROM read_parquet(?)
            WHERE amount > 0
        ) TO ? (FORMAT PARQUET)
        """,
        [str(bronze_path), str(out_path)],
    )
    return out_path
