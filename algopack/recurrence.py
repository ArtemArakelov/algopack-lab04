"""Рекуррентная задача: наибольший общий делитель (алгоритм Евклида).

Обе функции принимают два неотрицательных целых числа.

Недопустимый ввод:
    * TypeError  - аргумент не int (bool тоже отвергается);
    * ValueError - аргумент отрицательный.
gcd(0, 0) считается равным 0.

Глубина рекурсии gcd_recursive не больше ~1.44*log2(min(a, b)) + 2
(теорема Ламе), поэтому предел рекурсии Python (по умолчанию 1000,
см. sys.getrecursionlimit()) на практике не достигается.
"""


def _validate(a, b):
    for value in (a, b):
        if isinstance(value, bool) or not isinstance(value, int):
            raise TypeError(f"ожидалось целое число, получено {type(value).__name__}")
        if value < 0:
            raise ValueError(f"ожидалось неотрицательное число, получено {value}")


def gcd_iterative(a, b):
    """нод двух неотрицательных целых чисел (цикл)."""
    _validate(a, b)
    while b:
        a, b = b, a % b
    return a


def gcd_recursive(a, b):
    """нод двух неотрицательных целых чисел (рекурсия)."""
    _validate(a, b)
    return _gcd_rec(a, b)


def _gcd_rec(a, b):
    if b == 0:
        return a
    return _gcd_rec(b, a % b)
