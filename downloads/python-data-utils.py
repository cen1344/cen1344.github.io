"""cen1344 常用 Python 数据工具函数（零第三方依赖）"""
import csv
import json
from pathlib import Path
from statistics import mean


def load_json(path: str):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def save_json(path: str, data):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text(
        json.dumps(data, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )


def load_csv_dicts(path: str):
    with open(path, "r", encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def summarize_metric(values):
    vals = [float(v) for v in values]
    return {
        "count": len(vals),
        "mean": round(mean(vals), 4),
        "min": round(min(vals), 4),
        "max": round(max(vals), 4),
    }


if __name__ == "__main__":
    print(summarize_metric([0.82, 0.85, 0.84, 0.87]))
