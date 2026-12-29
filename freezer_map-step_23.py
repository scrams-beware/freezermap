# === Stage 23: Взвешенный рейтинг ===
# Project: FreezerMap
freezermap_ratings.py

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, Iterable, List, Sequence, Tuple


@dataclass(frozen=True)
class RatingSpec:
    """Описание взвешенного рейтинга для одной заготовки.

    Каждое поле описывает один показатель: ключ для извлечения значения,
    коэффициент веса и (опционально) функция нормализации, превращающая
    сырое значение в диапазон от 0 до 100.
    """

    key: str
    weight: float
    normalizer: "RatingNormalizer" = None  # type: ignore[assignment]


@dataclass(frozen=True)
class RatingNormalizer:
    """Преобразует сырое значение в баллы от 0 до 100.

    В качестве метрики используется линейная интерполяция между нижней
    и верхней границами, что делает рейтинг устойчивым к разным единицам
    измерения.
    """

    min_value: float
    max_value: float

    def __post_init__(self) -> None:
        if self.max_value < self.min_value:
            raise ValueError("max_value должен быть не меньше min_value")

    def normalize(self, value: float) -> float:
        if self.max_value == self.min_value:
            return 100.0
        return max(0.0, min(100.0, (value - self.min_value) / (self.max_value - self.min_value) * 100.0))


@dataclass(frozen=True)
class PreparedItem:
    """Простой контейнер для данных одной заготовки."""

    name: str
    box: str
    weight: float
    frozen_date: str


@dataclass
class RatingCalculator:
    """Вычисляет взвешенный рейтинг заготовки по набору показателей."""

    specs: List[RatingSpec] = field(default_factory=list)
    boxes: Dict[str, float] = field(default_factory=dict)

    def add_spec(self, spec: RatingSpec) -> "RatingCalculator":
        self.specs.append(spec)
        return self

    def add_box_factor(self, box: str, factor: float) -> "RatingCalculator":
        self.boxes[box] = factor
        return self

    def _raw_scores(self, item: PreparedItem) -> List[Tuple[float, float]]:
        """Возвращает список пар (сырое_значение, вес) для каждой заготовки."""
        scores: List[Tuple[float, float]] = []
        for spec in self.specs:
            raw_value = getattr(item, spec.key, None)
            if raw_value is None:
                continue
            if isinstance(spec.normalizer, RatingNormalizer):
                score = spec.normalizer.normalize(raw_value)
            else:
                score = float(raw_value)
            scores.append((score, spec.weight))
        return scores

    def calculate(self, item: PreparedItem) -> float:
        """Вычисляет взвешенную сумму показателей заготовки."""
        scores = self._raw_scores(item)
        if not scores:
            return 0.0
        total_weight = sum(weight for _, weight in scores)
        if total_weight == 0:
            return 0.0
        box_factor = self.boxes.get(item.box, 1.0)
        weighted_sum = sum(score * weight for score, weight in scores)
        return weighted_sum / total_weight * box_factor

    def rank(self, items: Iterable[PreparedItem]) -> List[Tuple[PreparedItem, float]]:
        """Сортирует заготовки по убыванию рейтинга."""
        return sorted(((self.calculate(item), item) for item in items), reverse=True)


def build_default_calculator() -> RatingCalculator:
    """Создаёт расчётчик с разумными начальными весами показателей."""
    calculator = RatingCalculator()
    calculator.add_spec(RatingSpec("weight", 0.3, RatingNormalizer(0.0, 5.0)))
    calculator.add_spec(RatingSpec("frozen_date", 0.7, RatingNormalizer(0.0, 30.0)))
    calculator.add_box_factor("box_a", 1.0)
    calculator.add_box_factor("box_b", 1.2)
    return calculator
