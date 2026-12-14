from pathlib import Path
from src.bronze.ingest import ingest_bronze
from src.silver.transform import transform_silver
from src.gold.aggregate import aggregate_gold


def run_medallion(base_dir: Path = Path("data")) -> Path:
    bronze = ingest_bronze(base_dir)
    silver = transform_silver(bronze, base_dir)
    gold = aggregate_gold(silver, base_dir)
    print(f"Medallion pipeline completed. Gold output: {gold}")
    return gold


if __name__ == "__main__":
    run_medallion()
