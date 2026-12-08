"""Benchmark сортировок.

Генерация входа и копирование не входят в измеряемое время: для каждого
повтора берётся независимая копия (list(data)) до запуска таймера.
В таблицу идёт медиана по повторам (устойчива к выбросам).

Запуск:  py -m algopack.benchmark --out benchmark_report.md
"""

import argparse
import math
import statistics
import time

from .generators import all_generators
from .sorting import insertion_sort, merge_sort

algorithms = {
    "insertion_sort": (insertion_sort, "O(n^2)", lambda n: n * n),
    "merge_sort": (merge_sort, "O(n log n)", lambda n: n * math.log2(n)),
}


def measure(func, data, repeats):
    """Список времён (сек) по `repeats` запускам, каждый на своей копии data."""
    times = []
    for _ in range(repeats):
        copy = list(data)          # копия вне измерения
        start = time.perf_counter()
        func(copy)
        times.append(time.perf_counter() - start)
    return times


def run_benchmark(sizes=(100, 1000, 10000), repeats=5, seed=42, datasets=None):
    """Вернуть список строк-словарей: algorithm, dataset, n, median_s, min_s."""
    if repeats < 5:
        raise ValueError("repeats должно быть не меньше 5")
    rows = []
    for dataset in datasets or all_generators:
        for n in sizes:
            data = all_generators[dataset](n, seed)   # генерация вне измерения
            for name, (func, _, _) in algorithms.items():
                times = measure(func, data, repeats)
                rows.append({"algorithm": name, "dataset": dataset, "n": n,
                             "median_s": statistics.median(times), "min_s": min(times)})
    return rows


def to_markdown(rows, sizes, repeats, seed):
    """Markdown-отчёт: таблица времён + сопоставление с ожидаемой сложностью."""
    lines = ["# Отчёт benchmark", "",
             f"Повторов: {repeats}, seed: {seed}, время - медиана, мс. "
             "Генерация и копирование входа в время не входят.", "",
             "| алгоритм | набор | " + " | ".join(f"n={n}" for n in sizes) + " |",
             "|---|---|" + "---|" * len(sizes)]
    index = {(r["algorithm"], r["dataset"], r["n"]): r["median_s"] for r in rows}
    datasets = list(dict.fromkeys(r["dataset"] for r in rows))
    for name in algorithms:
        for ds in datasets:
            cells = " | ".join(f"{index[(name, ds, n)] * 1000:.3f}" for n in sizes)
            lines.append(f"| {name} | {ds} | {cells} |")
    lo, hi = sizes[-2], sizes[-1]
    lines += ["", "## Сопоставление с ожидаемой сложностью", "",
              f"Рост времени при увеличении n с {lo} до {hi} "
              "(набор random) против теоретического роста.", "",
              "| алгоритм | ожидание | теор. рост | измеренный рост |", "|---|---|---|---|"]
    for name, (_, label, cost) in algorithms.items():
        theory = cost(hi) / cost(lo)
        real = index[(name, "random", hi)] / index[(name, "random", lo)]
        lines.append(f"| {name} | {label} | x{theory:.1f} | x{real:.1f} |")
    return "\n".join(lines) + "\n"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sizes", type=int, nargs="+", default=[100, 1000, 10000])
    parser.add_argument("--repeats", type=int, default=5)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--out", default="benchmark_report.md")
    args = parser.parse_args(argv)
    rows = run_benchmark(args.sizes, args.repeats, args.seed)
    report = to_markdown(rows, args.sizes, args.repeats, args.seed)
    with open(args.out, "w", encoding="utf-8") as f:
        f.write(report)
    print(report)


if __name__ == "__main__":
    main()
