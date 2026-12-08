"""Quickselect: k-й по порядку элемент без полной сортировки."""

import random


def quickselect(items, k, key=None, seed=None):
    """Вернуть k-й наименьший элемент (k считается с 0). Среднее O(n).

    Входной список не изменяется. Используется трёхстороннее разбиение
    со случайным опорным элементом (seed - для воспроизводимости).

    Ошибки: TypeError - items не list/tuple или k не int;
            IndexError - k вне диапазона 0..len(items)-1 (в т.ч. пустой список).
    """
    if not isinstance(items, (list, tuple)):
        raise TypeError("ожидался list или tuple")
    if isinstance(k, bool) or not isinstance(k, int):
        raise TypeError("k должен быть целым числом")
    if not 0 <= k < len(items):
        raise IndexError(f"k={k} вне диапазона 0..{len(items) - 1}")
    rng = random.Random(seed)
    kf = key if key is not None else (lambda x: x)
    data = list(items)
    while True:
        # берём случайный опорный элемент и делим список на три части
        pivot = kf(data[rng.randrange(len(data))])
        less = [x for x in data if kf(x) < pivot]
        equal = [x for x in data if not (kf(x) < pivot) and not (pivot < kf(x))]
        if k < len(less):
            # искомый элемент среди меньших
            data = less
        elif k < len(less) + len(equal):
            # попали в группу равных, значит нашли
            return equal[k - len(less)]
        else:
            # ищем среди больших, сдвигаем k на уже отброшенные элементы
            k -= len(less) + len(equal)
            data = [x for x in data if pivot < kf(x)]
