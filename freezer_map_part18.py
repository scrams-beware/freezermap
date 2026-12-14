# === Stage 18: Топ записей ===
# Project: FreezerMap
from collections import Counter
from datetime import date


class FreezerRecord:
    def __init__(self, name, box, weight, frozen_date):
        self.name = name
        self.box = box
        self.weight = weight
        self.frozen_date = frozen_date


def top_n_by_weight(records, n=5):
    counts = Counter(
        r.weight for r in records if r.weight is not None
    )
    return [
        r for r, _ in sorted(
            counts.most_common(n),
            key=lambda item: item[0],
            reverse=True,
        )
    ]


def top_n_by_date(records, n=5):
    counts = Counter(
        r.frozen_date for r in records if r.frozen_date is not None
    )
    return [
        r for r, _ in sorted(
            counts.most_common(n),
            key=lambda item: item[0],
            reverse=True,
        )
    ]


def top_n_by_box(records, n=5):
    counts = Counter(
        r.box for r in records if r.box is not None
    )
    return [
        r for r, _ in sorted(
            counts.most_common(n),
            key=lambda item: item[0],
            reverse=True,
        )
    ]


def top_n(records, field, n=5):
    if field == "weight":
        return top_n_by_weight(records, n)
    if field == "frozen_date":
        return top_n_by_date(records, n)
    if field == "box":
        return top_n_by_box(records, n)
    raise ValueError(f"Неизвестный показатель: {field}")
