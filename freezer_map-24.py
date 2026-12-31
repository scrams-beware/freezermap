# === Stage 24: Активность по дням недели ===
# Project: FreezerMap
import collections
from datetime import datetime

DAY_ORDER = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]


def build_day_activity(frozen_items):
    """Собирает активность по дням недели из списка заготовок.

    Каждая заготовка имеет дату заморозки в поле freeze_date (str, "YYYY-MM-DD").
    Возвращает словарь {день_недели: количество_замороженных}.
    """
    counts = collections.defaultdict(int)
    for item in frozen_items:
        date_str = item.get("freeze_date")
        if not date_str:
            continue
        try:
            day = datetime.strptime(date_str, "%Y-%m-%d").strftime("%a")
        except ValueError:
            continue
        counts[DAY_ORDER.index(day)] += 1
    return counts


def render_activity_map(activity):
    """Формирует текстовую карту активности по дням недели.

    activity - словарь {день_недели: количество}, полученный из build_day_activity.
    Возвращает строку с визуальным представлением активности.
    """
    rows = []
    for day_index, day_name in enumerate(DAY_ORDER):
        count = activity.get(day_index, 0)
        bar = "#" * count
        rows.append(f"{day_name}: {count:>3}  {bar}")
    return "\n".join(rows)


def print_activity_map(frozen_items):
    """Печатает текстовую карту активности по дням недели.

    frozen_items - итерируемый объект заготовок с полем freeze_date.
    """
    activity = build_day_activity(frozen_items)
    print("Карта активности по дням недели:")
    print(render_activity_map(activity))
    print()
