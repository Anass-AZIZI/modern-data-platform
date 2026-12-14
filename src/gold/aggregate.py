from pathlib import Path
import duckdb


def aggregate_gold(silver_path: Path, base_dir: Path = Path("data")) -> Path:
    gold_dir = base_dir / "gold"
    gold_dir.mkdir(parents=True, exist_ok=True)
    out_path = gold_dir / "category_kpis.parquet"

    con = duckdb.connect()
    con.execute(
        """
        COPY (
            SELECT
                category,
                COUNT(*) AS total_orders,
                SUM(amount) AS total_revenue,
                AVG(amount) AS avg_order_value
            FROM read_parquet(?)
            GROUP BY category
            ORDER BY total_revenue DESC
        ) TO ? (FORMAT PARQUET)
        """,
        [str(silver_path), str(out_path)],
    )
    return out_path
