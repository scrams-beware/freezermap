# === Stage 13: Статусы записей ===
# Project: FreezerMap
"""
Модуль жизненного цикла «заготовки» в FreezerMap.
Определяет статусы и допустимые переходы между ними.

Статусы:
    raw      - только что заморожена
    stored   - хранится в морозилке
    retrieved - извлечена для использования
    used     - полностью израсходована
    expired  - просрочена (недопустимое состояние для перехода дальше)

Таблица переходов описывает, какие статусы могут следовать друг за другом.
"""

RAW = "raw"
STORED = "stored"
RETRIEVED = "retrieved"
USED = "used"
EXPIRED = "expired"

LIFECYCLE_STATUSES = [
    RAW,
    STORED,
    RETRIEVED,
    USED,
    EXPIRED,
]

ALLOWED_TRANSITIONS = {
    RAW: [STORED, EXPIRED],
    STORED: [RETRIEVED, EXPIRED],
    RETRIEVED: [USED, EXPIRED],
    USED: [],
    EXPIRED: [],
}


def is_valid_transition(current_status, next_status):
    """Проверяет, допустим ли переход из current_status в next_status."""
    return next_status in ALLOWED_TRANSITIONS.get(current_status, [])


def next_valid_statuses(current_status):
    """Возвращает список допустимых следующих статусов."""
    return list(ALLOWED_TRANSITIONS.get(current_status, []))


def is_terminal(status):
    """Проверяет, является ли статус конечным (без допустимых переходов)."""
    return not ALLOWED_TRANSITIONS.get(status, [])


def is_expired(status):
    """Проверяет, находится ли заготовка в конечной (просроченной) стадии."""
    return status in (USED, EXPIRED)
