"""Вся логика взаимодействия с Redis — в одном месте.

Задание 1: метод инкремента счётчика заходов (INCR).
Задание 2: метод получения значения ключа из хранилища.
"""
import os

import redis

REDIS_HOST = os.getenv("REDIS_HOST", "localhost")
REDIS_PORT = int(os.getenv("REDIS_PORT", "6379"))
REDIS_DB = int(os.getenv("REDIS_DB", "0"))

VISITS_KEY = "visits"  # имя ключа, под которым лежит счётчик

# decode_responses=True — чтобы get() возвращал str, а не bytes
_redis = redis.Redis(
    host=REDIS_HOST,
    port=REDIS_PORT,
    db=REDIS_DB,
    decode_responses=True,
)


def increment_visits() -> int:
    """Задание 1. Фиксирует заход клиента и возвращает новое значение.

    INCR атомарен: даже при одновременных запросах Redis не потеряет
    ни одного инкремента, так что счётчик всегда честный.
    """
    return int(_redis.incr(VISITS_KEY))


def get_visits() -> int:
    """Задание 2. Достаёт значение ключа из хранилища.

    Если ключа ещё нет (Redis перезапускали, а заходов не было),
    считаем счётчик нулевым, а не падаем с ошибкой.
    """
    value = _redis.get(VISITS_KEY)
    return int(value) if value is not None else 0


def ping() -> bool:
    """Проверка, что Redis доступен (используется при старте и в тестах)."""
    try:
        return _redis.ping()
    except redis.ConnectionError:
        return False
