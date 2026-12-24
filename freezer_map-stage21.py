# === Stage 21: Очерёдность ===
# Project: FreezerMap
def select_first_to_eat(preparations):
    """
    Выбирает заготовку с самой ранней датой заморозки.

    Аргумент:
        preparations - список словарей с полями:
            name (str)       - название заготовки
            box (str)        - ящик
            weight (float)   - вес в граммах
            frozen_date (date) - дата заморозки

    Возвращает словарь выбранной заготовки или None, если список пуст.
    При равенстве дат выбирается самая лёгкая заготовка,
    чтобы съесть её первой.
    """
    if not preparations:
        return None

    best = None
    for item in preparations:
        if best is None:
            best = item
            continue
        if item["frozen_date"] < best["frozen_date"]:
            best = item
        elif item["frozen_date"] == best["frozen_date"]:
            if item["weight"] < best["weight"]:
                best = item
    return best


def select_first_to_eat_by_name(preparations):
    """
    Выбор заготовки по дате заморозки с возвратом её названия.

    Аргумент:
        preparations - список словарей (см. select_first_to_eat).

    Возвращает строку с названием выбранной заготовки или None.
    """
    chosen = select_first_to_eat(preparations)
    if chosen is None:
        return None
    return chosen["name"]


def format_report(preparations):
    """
    Формирует строку отчёта о первой заготовке к употреблению.

    Возвращает None при пустом списке, иначе строку вида:
        "Съесть первой: <название> (<ящик>, <дата>, <вес> г)."
    """
    chosen = select_first_to_eat(preparations)
    if chosen is None:
        return None
    return (
        f"Съесть первой: {chosen['name']} "
        f"({chosen['box']}, {chosen['frozen_date']}, {chosen['weight']} г)."
    )
