# === Stage 14: Смена статуса ===
# Project: FreezerMap
from datetime import date
from enum import Enum


class Status(Enum):
    FROZEN = "frozen"
    IN_PROGRESS = "in_progress"
    CONSUMED = "consumed"


class TransitionError(Exception):
    def __init__(self, message, status_from, status_to):
        super().__init__(message)
        self.status_from = status_from
        self.status_to = status_to


class FreezerMap:
    def __init__(self):
        self._boxes = {}
        self._ingredients = {}

    def add_box(self, name, location):
        self._boxes[name] = {"name": name, "location": location}

    def add_ingredient(
        self,
        name,
        box,
        weight,
        frozen_date,
        status=Status.FROZEN,
        reason=None,
    ):
        if box not in self._boxes:
            raise KeyError(f"Box {box!r} does not exist")

        key = (box, name, frozen_date)
        if key in self._ingredient_index:
            raise ValueError(f"Ingredient {name!r} in box {box!r} already exists on {frozen_date!r}")

        self._ingredient_index[key] = {
            "name": name,
            "box": box,
            "weight": weight,
            "frozen_date": frozen_date,
            "status": status,
            "reason": reason,
        }
        self._ingredients[name] = self._ingredient_index[key]
        return self._ingredients[name]

    def get_ingredient(self, name, box, frozen_date):
        return self._ingredient_index.get((box, name, frozen_date))

    def set_status(self, name, box, frozen_date, new_status, reason=None):
        ingredient = self.get_ingredient(name, box, frozen_date)
        if not ingredient:
            raise KeyError(f"Ingredient {name!r} in box {box!r} on {frozen_date!r} not found")

        current = ingredient["status"]
        if new_status not in self._valid_transitions(current):
            raise TransitionError(
                f"Invalid transition from {current.value!r} to {new_status.value!r}",
                current,
                new_status,
            )

        ingredient["status"] = new_status
        ingredient["reason"] = reason
        return ingredient

    @staticmethod
    def _valid_transitions(status):
        return {
            Status.FROZEN: {Status.IN_PROGRESS, Status.CONSUMED},
            Status.IN_PROGRESS: {Status.CONSUMED},
            Status.CONSUMED: set(),
        }
