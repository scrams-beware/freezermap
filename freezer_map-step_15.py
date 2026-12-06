# === Stage 15: Недельный отчёт ===
# Project: FreezerMap
freezer_map_weekly_report.py

from datetime import date
from collections import defaultdict


def build_weekly_report(preparations, freezer, start_date, end_date):
    """Формирует недельный отчёт по заготовкам и ящикам.

    parameters:
        preparations - список заготовок с полями name, box, weight, frozen_date
        freezer - словарь ящиков: box -> {name, weight}
        start_date - первая дата отчёта (datetime.date)
        end_date - последняя дата отчёта (datetime.date)

    returns:
        список строк в формате таблицы для текстового вывода
    """
    rows = []
    headers = ["Неделя", "Дата", "Заготовка", "Ящик", "Вес (кг)", "Сумма (кг)"]
    rows.append(" | ".join(headers))
    rows.append("-" * 60)

    dates = [start_date, end_date]
    for i in range(len(dates) - 1):
        week_start = dates[i]
        week_end = dates[i + 1]
        week_label = f"{week_start} - {week_end}"

        box_totals = defaultdict(float)
        prep_totals = defaultdict(float)

        for prep in preparations:
            frozen = prep["frozen_date"]
            if week_start <= frozen <= week_end:
                box_key = prep["box"]
                box_totals[box_key] += prep["weight"]
                prep_totals[prep["name"]] += prep["weight"]

        total_weight = sum(box_totals.values())
        rows.append(f"{week_label} | {week_start} | "
                    f"{week_end} | "
                    f"{', '.join(prep_totals.keys())} | "
                    f"{sum(prep_totals.values()):.2f} | {total_weight:.2f}")

    return rows


def print_weekly_report(rows):
    for row in rows:
        print(row)


def main():
    sample_prep = [
        {"name": "Морковь", "box": "A1", "weight": 1.5, "frozen_date": date(2024, 1, 10)},
        {"name": "Говядина", "box": "A2", "weight": 2.3, "frozen_date": date(2024, 1, 12)},
        {"name": "Морковь", "box": "A1", "weight": 0.8, "frozen_date": date(2024, 1, 15)},
    ]

    sample_freezer = {
        "A1": {"name": "Ящик A1", "weight": 5.0},
        "A2": {"name": "Ящик A2", "weight": 5.0},
    }

    start = date(2024, 1, 10)
    end = date(2024, 1, 19)

    rows = build_weekly_report(sample_prep, sample_freezer, start, end)
    print_weekly_report(rows)
