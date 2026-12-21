# === Stage 20: Сравнение периодов ===
# Project: FreezerMap
from dataclasses import dataclass


@dataclass(frozen=True)
class KeyMetric:
    name: str
    value: float


def compare_periods(period_a, period_b):
    """Сравнивает два списка метрик по ключевым показателям.

    period_a и period_b - списки объектов KeyMetric.
    Возвращает словарь с результатами сравнения.
    """
    result = {
        "a_count": len(period_a),
        "b_count": len(period_b),
        "a_higher": [],
        "b_higher": [],
        "equal": [],
        "a_only": [],
        "b_only": [],
    }

    metrics_a = {m.name: m for m in period_a}
    metrics_b = {m.name: m for m in period_b}

    common_metrics = set(metrics_a.keys()) & set(metrics_b.keys())

    for name in sorted(common_metrics):
        value_a = metrics_a[name].value
        value_b = metrics_b[name].value

        if value_a > value_b:
            result["a_higher"].append(name)
        elif value_b > value_a:
            result["b_higher"].append(name)
        else:
            result["equal"].append(name)

    result["a_only"] = sorted(metrics_a.keys()) - set(common_metrics)
    result["b_only"] = sorted(metrics_b.keys()) - set(common_metrics)

    return result


def summary(compare_result):
    """Формирует текстовое резюме сравнения периодов."""
    lines = []

    lines.append(f"Сравнение периодов:")
    lines.append(f"  Период A: {compare_result['a_count']} метрик")
    lines.append(f"  Период B: {compare_result['b_count']} метрик")

    if compare_result["a_higher"]:
        lines.append(f"  Выше в A: {', '.join(compare_result['a_higher'])}")

    if compare_result["b_higher"]:
        lines.append(f"  Выше в B: {', '.join(compare_result['b_higher'])}")

    if compare_result["equal"]:
        lines.append(f"  Равны: {', '.join(compare_result['equal'])}")

    if compare_result["a_only"]:
        lines.append(f"  Только в A: {', '.join(compare_result['a_only'])}")

    if compare_result["b_only"]:
        lines.append(f"  Только в B: {', '.join(compare_result['b_only'])}")

    return "\n".join(lines)
