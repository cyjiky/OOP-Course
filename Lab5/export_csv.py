from pathlib import Path
from typing import List
import pandas as pd

from path import EXPORT_DIR, IMPORT_DIR


COLUMNS: List[str] = ["name", "x1", "x2", "x3", "x4"]
MAX: int = 100

def naming_csv():
    for i in range(1, MAX + 1):
        file_path = EXPORT_DIR / f"export_{i}.csv"
        if not file_path.exists():
            return file_path
    return None


def export_to_csv(arr):
    file_path = naming_csv()

    rows = [list(row) for row in arr]
    df = pd.DataFrame(rows, columns=COLUMNS)
    df.to_csv(file_path, index=False, encoding="utf-8-sig")
    return file_path


def import_csv():
    for file_path in sorted(IMPORT_DIR.iterdir()):
        if not file_path.is_file() or file_path.suffix.lower() != ".csv":
            continue

        df = pd.read_csv(file_path, encoding="utf-8-sig")
        if list(df.columns) != COLUMNS:
            continue

        return [
            (
                str(row["name"]),
                int(row["x1"]),
                int(row["x2"]),
                int(row["x3"]),
                int(row["x4"]),
            )
            for _, row in df.iterrows()
        ]
    return []


if __name__ == "__main__":
    test_arr = [
        ("Крапка", 10, 130, 10, 130),
        ("Лінія", 45, 23, 400, 327),
    ]
    export_to_csv(test_arr)

    print(import_csv())