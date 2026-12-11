# === Stage 17: Аномальные значения ===
# Project: FreezerMap
import statistics
from datetime import datetime


def _parse_date(value):
    if value is None:
        return None
    if isinstance(value, datetime):
        return value
    return datetime.fromisoformat(str(value).strip())


def _is_outlier(value, mean, std_dev, k=2.0):
    if std_dev == 0:
        return False
    z = abs(value - mean) / std_dev
    return z > k


def detect_anomalies(records, field="weight"):
    values = [
        record[field]
        for record in records
        if record.get(field) is not None
    ]

    if not values:
        return []

    mean = statistics.mean(values)
    std_dev = statistics.pstdev(values)

    if std_dev == 0:
        return []

    outliers = []
    for record in records:
        value = record.get(field)
        if value is None:
            continue
        if _is_outlier(value, mean, std_dev):
            outliers.append({
                "record": record,
                "value": value,
                "mean": mean,
                "std_dev": std_dev,
                "z_score": abs(value - mean) / std_dev,
            })

    outliers.sort(key=lambda item: item["z_score"], reverse=True)
    return outliers


def summarize_anomalies(records, field="weight"):
    values = [
        record[field]
        for record in records
        if record.get(field) is not None
    ]
    if not values:
        return {"total": 0, "outliers": 0, "mean": None}

    mean = statistics.mean(values)
    std_dev = statistics.pstdev(values)
    outliers = detect_anomalies(records, field)

    return {
        "total": len(values),
        "outliers": len(outliers),
        "mean": mean,
        "std_dev": std_dev,
    }
