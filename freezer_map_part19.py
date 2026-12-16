# === Stage 19: Прогноз сроков ===
# Project: FreezerMap
freezermap.forecast.py

from datetime import date

# Пороги хранения заготовок в днях. Ключ — название заготовки,
# значение — максимальное количество дней до оттаивания.
DEFAULT_SHELF_LIFE = {
    "мясо": 60,
    "рыба": 30,
    "овощи": 90,
    "ягоды": 120,
    "соус": 45,
}

# Источники данных, доступные для прогноза.
Box = object  # ящик


class ForecastError(Exception):
    pass


def predict_expiry(blast_date, product_name, known_intervals):
    """Прогноз ближайших сроков для заготовки.

    На основе предыдущих интервалов (список пар (дата_заморозки, дата_оттаивания))
    строит прогноз для новой заготовки с заданной датой заморозки.

    Возвращает список дат оттаивания, отсортированный по возрастанию.
    """
    if not isinstance(blast_date, date):
        raise ForecastError("Дата заморозки должна быть объектом date")

    if not known_intervals:
        return []

    intervals = []
    for entry in known_intervals:
        if not isinstance(entry, tuple) or len(entry) != 2:
            raise ForecastError("Интервал должен быть парой (заморозка, оттаивание)")
        if not isinstance(entry[0], date) or not isinstance(entry[1], date):
            raise ForecastError("Даты в интервале должны быть объектами date")
        intervals.append((entry[0], entry[1]))

    # Вычисляем интервалы хранения в днях.
    durations = []
    for start, end in intervals:
        delta = (end - start).days
        if delta > 0:
            durations.append(delta)

    if not durations:
        return []

    # Берём медианный интервал для устойчивости прогноза.
    durations.sort()
    mid = len(durations) // 2
    if len(durations) % 2 == 0:
        median = (durations[mid - 1] + durations[mid]) // 2
    else:
        median = durations[mid]

    # Прогнозируем срок хранения с учётом типа продукта.
    base_life = DEFAULT_SHELF_LIFE.get(product_name, DEFAULT_SHELF_LIFE["мясо"])

    # Находим минимальный и максимальный прогнозируемый срок.
    min_life = min(base_life, median)
    max_life = max(base_life, median)

    # Генерируем список дат оттаивания от минимального до максимального срока.
    expiry_dates = []
    for days in range(min_life, max_life + 1, 7):
        expiry_dates.append(blast_date + timedelta(days=days))

    return expiry_dates


def summarize(blast_date, product_name, known_intervals):
    """Краткое резюме прогноза: минимальная и максимальная дата оттаивания."""
