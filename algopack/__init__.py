"""Алгоритмический мини-пакет (лабораторная работа 4)."""

from .errors import EmptyStructureError
from .generators import (
    all_generators,
    many_duplicates,
    nearly_sorted,
    random_list,
    reversed_list,
    sorted_list,
)
from .recurrence import gcd_iterative, gcd_recursive
from .selection import quickselect
from .sorting import insertion_sort, merge_sort
from .structures import PriorityQueue

__all__ = [
    "EmptyStructureError", "all_generators", "PriorityQueue",
    "gcd_iterative", "gcd_recursive", "insertion_sort", "merge_sort",
    "many_duplicates", "nearly_sorted", "quickselect",
    "random_list", "reversed_list", "sorted_list",
]
