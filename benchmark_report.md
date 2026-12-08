# Отчёт benchmark

Повторов: 5, seed: 42, время - медиана, мс. Генерация и копирование входа в время не входят.

| алгоритм | набор | n=100 | n=1000 | n=10000 |
|---|---|---|---|---|
| insertion_sort | random | 0.228 | 23.389 | 1614.701 |
| insertion_sort | sorted | 0.008 | 0.086 | 0.844 |
| insertion_sort | reversed | 0.343 | 45.125 | 3780.882 |
| insertion_sort | nearly_sorted | 0.013 | 0.427 | 39.283 |
| insertion_sort | duplicates | 0.211 | 18.628 | 1686.571 |
| merge_sort | random | 0.174 | 2.053 | 21.751 |
| merge_sort | sorted | 0.080 | 1.063 | 16.060 |
| merge_sort | reversed | 0.106 | 1.037 | 14.949 |
| merge_sort | nearly_sorted | 0.069 | 0.938 | 23.783 |
| merge_sort | duplicates | 0.127 | 1.380 | 19.363 |

## Сопоставление с ожидаемой сложностью

Рост времени при увеличении n с 1000 до 10000 (набор random) против теоретического роста.

| алгоритм | ожидание | теор. рост | измеренный рост |
|---|---|---|---|
| insertion_sort | O(n^2) | x100.0 | x69.0 |
| merge_sort | O(n log n) | x13.3 | x10.6 |
