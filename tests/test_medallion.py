from pathlib import Path
import duckdb
from src.main import run_medallion


def test_medallion_pipeline_end_to_end(tmp_path: Path):
    gold_path = run_medallion(base_dir=tmp_path)
    assert gold_path.exists()

    rows = duckdb.connect().execute(
        "SELECT category, total_orders, total_revenue FROM read_parquet(?) ORDER BY category",
        [str(gold_path)],
    ).fetchall()

    assert rows == [
        ("books", 1, 45.0),
        ("electronics", 2, 370.0),
    ]
