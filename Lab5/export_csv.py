from typing import List
import pandas as pd

from path import EXPORT_DIR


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


if __name__ == "__main__":
    test_arr = [
        ("Крапка", 10, 130, 10, 130),
        ("Лінія", 45, 23, 400, 327),
    ]
    export_to_csv(test_arr)