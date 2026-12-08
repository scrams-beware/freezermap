# === Stage 16: Скользящее среднее ===
# Project: FreezerMap
from collections import deque


def moving_average(values, window):
    if window <= 0:
        raise ValueError("window должен быть положительным целым числом")
    if not values:
        return []

    result = []
    queue = deque(maxlen=window)
    running = 0.0

    for value in values:
        queue.append(value)
        running += value
        if len(queue) == window:
            result.append(running / window)

    return result


def moving_average_by_freeze_date(records, field, window):
    """
    Рассчитывает скользящее среднее по числовому показателю заготовки,
    группируя данные по дате заморозки.

    records: список заготовок с полями 'freeze_date' (str, формат YYYY-MM-DD)
             и числовым показателем из поля 'field'.
    field:   имя числового поля заготовки (например, 'weight' или 'consumption').
    window:  размер скользящего окна в днях.

    Возвращает список кортежей (date, average) для каждой даты,
    где скользящее среднее вычисляется по всем заготовкам за последние
    `window` дней включительно текущей даты.
    """
    if window <= 0:
        raise ValueError("window должен быть положительным целым числом")

    dates = sorted(set(r.get(field) for r in records))
    if not dates:
        return []

    result = []
    for current in dates:
        window_values = [
            r[field] for r in records
            if current - window < r.get(field) <= current
        ]
        if window_values:
            average = sum(window_values) / len(window_values)
            result.append((current, average))

    return result
