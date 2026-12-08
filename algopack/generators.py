"""Генераторы тестовых наборов. Все принимают n и seed (воспроизводимость).

Одинаковые (n, seed) всегда дают одинаковый список; используется
отдельный random.Random(seed), глобальный генератор не затрагивается.
"""

import random


def _check_n(n):
    if isinstance(n, bool) or not isinstance(n, int) or n < 0:
        raise ValueError("n должно быть неотрицательным целым")


def random_list(n, seed=None):
    """Случайный набор целых чисел (в т.ч. отрицательных)."""
    _check_n(n)
    rng = random.Random(seed)
    return [rng.randint(-n, n) for _ in range(n)]


def sorted_list(n, seed=None):
    """Отсортированный по возрастанию набор."""
    values = random_list(n, seed)
    values.sort()  # допустимо: это генератор, а не реализация сортировки
    return values


def reversed_list(n, seed=None):
    """Набор, отсортированный по убыванию."""
    return sorted_list(n, seed)[::-1]


def nearly_sorted(n, seed=None, swaps=None):
    """Отсортированный набор с несколькими переставленными парами (по умолчанию ~1% n)."""
    values = sorted_list(n, seed)
    if n < 2:
        return values
    rng = random.Random(seed)
    # портим порядок: меняем местами случайные пары
    for _ in range(swaps if swaps is not None else max(1, n // 100)):
        i, j = rng.randrange(n), rng.randrange(n)
        values[i], values[j] = values[j], values[i]
    return values


def many_duplicates(n, seed=None, distinct=10):
    """Набор, где всего около `distinct` различных значений."""
    _check_n(n)
    rng = random.Random(seed)
    return [rng.randint(-(distinct // 2), distinct // 2) for _ in range(n)]


all_generators = {
    "random": random_list,
    "sorted": sorted_list,
    "reversed": reversed_list,
    "nearly_sorted": nearly_sorted,
    "duplicates": many_duplicates,
}
