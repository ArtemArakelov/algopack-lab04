"""Сортировки: insertion (квадратичная) и merge (эффективная).

Обе функции возвращают новый список, входной не изменяется.
Обе устойчивы (равные по key элементы сохраняют исходный порядок).
Параметр key работает как в sorted(): функция элемент -> ключ сравнения.

Неверный ввод:
    * TypeError, если items не list и не tuple (строки и генераторы
      отвергаются намеренно, чтобы поведение было однозначным);
    * TypeError, если key не None и не вызываемый объект;
    * TypeError пробрасывается из сравнения, если элементы несравнимы
      (например, int и str).
Пустой список, дубликаты и отрицательные числа поддерживаются.
list.sort и sorted в реализации не используются.
"""


def _check(items, key):
    if not isinstance(items, (list, tuple)):
        raise TypeError(f"ожидался list или tuple, получен {type(items).__name__}")
    if key is not None and not callable(key):
        raise TypeError("key должен быть None или вызываемым объектом")


def insertion_sort(items, key=None):
    """Сортировка вставками, O(n^2), устойчивая. Возвращает новый список."""
    _check(items, key)
    # копируем, чтобы не менять входной список
    result = list(items)
    # ключи считаем один раз, чтобы не вызывать key много раз
    keys = [key(x) for x in result] if key else result
    for i in range(1, len(result)):
        cur, cur_key = result[i], keys[i]
        j = i - 1
        # сдвигаем большие элементы вправо, знак строго больше,
        # поэтому равные не меняются местами и сортировка устойчивая
        while j >= 0 and keys[j] > cur_key:
            result[j + 1] = result[j]
            if key:
                keys[j + 1] = keys[j]
            j -= 1
        result[j + 1] = cur
        if key:
            keys[j + 1] = cur_key
    return result


def merge_sort(items, key=None):
    """Сортировка слиянием, O(n log n), устойчивая. Возвращает новый список."""
    _check(items, key)
    result = list(items)
    if len(result) < 2:
        return result
    keys = [key(x) for x in result] if key else result
    # храним пары (ключ, элемент), чтобы сортировать по ключу
    pairs = list(zip(keys, result))
    return [value for _, value in _merge_sort(pairs)]


def _merge_sort(pairs):
    # база рекурсии: в списке 0 или 1 элемент, он уже отсортирован
    if len(pairs) < 2:
        return pairs
    mid = len(pairs) // 2
    left = _merge_sort(pairs[:mid])
    right = _merge_sort(pairs[mid:])
    merged = []
    i = j = 0
    while i < len(left) and j < len(right):
        # при равных ключах берём левый элемент, так порядок сохраняется
        if left[i][0] <= right[j][0]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged
