import sqlite3
from pathlib import Path
import pandas as pd

def get_data_dir() -> Path:
    project_root = Path(__file__).resolve().parents[1]
    data_dir = project_root / "data"
    data_dir.mkdir(exist_ok=True)
    return data_dir

def export_csv_excel(df: pd.DataFrame, name: str) -> tuple[str, str]:
    data_dir = get_data_dir()
    csv_path = data_dir / f"{name}.csv"
    xlsx_path = data_dir / f"{name}.xlsx"

    df.to_csv(csv_path, index=False)
    df.to_excel(xlsx_path, index=False)

    return str(csv_path), str(xlsx_path)

def export_sqlite(df: pd.DataFrame, db_name: str, table_name: str, mode: str = "append") -> str:
    """
    mode: "append" keeps adding rows; "replace" overwrites the table each run.
    """
    data_dir = get_data_dir()
    db_path = data_dir / db_name

    conn = sqlite3.connect(db_path)
    df.to_sql(table_name, conn, if_exists=mode, index=False)
    conn.close()

    return str(db_path)
