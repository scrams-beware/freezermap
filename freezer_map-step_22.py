# === Stage 22: Календарная сетка ===
# Project: FreezerMap
from datetime import date


def render_freezer_month(jars, month, year):
    """
    Календарная сетка одного месяца по годам.
    jars: список кортежей (name, jar, weight, frozen_date)
    month: 1-12
    year: год
    Возвращает строку-сетку.
    """
    days_in_month = 31 if month in (1, 3, 5, 7, 8, 10, 12) else (30 if month in (4, 6, 9, 11) else 29 if leap_year(year) else 28)
    first_weekday = weekday_of(first_day(month, year))
    header = " ".join(f"{name[:6]:>6}" for name, jar, weight, _ in jars)
    calendar = [""] * first_weekday
    for day in range(1, days_in_month + 1):
        calendar.append(f"{day:02d}")
    rows = []
    for i in range(0, len(calendar), 7):
        rows.append(" ".join(calendar[i:i + 7]))
    lines = [header, ""]
    for row in rows:
        lines.append(row)
    return "\n".join(lines)


def first_day(month, year):
    """Первое число месяца 2000-01-01."""
    return date(year, month, 1)


def leap_year(year):
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


def weekday_of(d):
    """Понедельник = 0, Воскресенье = 6."""
    return (d.weekday() + 1) % 7


if __name__ == "__main__":
    data = [("Яблоки", "A1", 2.5, date(2024, 1, 15)),
            ("Говядина", "A1", 1.8, date(2024, 1, 20)),
            ("Мороженое", "B2", 4.0, date(2024, 2, 5))]
    print(render_freezer_month(data, 1, 2024))
