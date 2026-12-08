"""Структура данных: очередь с приоритетом (двоичная мин-куча).

Меньшее значение priority извлекается раньше. Элементы с равным
приоритетом извлекаются в порядке добавления (fifo).

Операции: push(item, priority) - O(log n), pop() - O(log n),
peek() - O(1), len(q), bool(q).
pop() и peek() на пустой очереди вызывают EmptyStructureError.
"""

from .errors import EmptyStructureError


class PriorityQueue:
    def __init__(self):
        self._heap = []      # элементы (priority, порядковый номер, item)
        self._counter = 0

    def push(self, item, priority=0):
        """Добавить элемент с приоритетом (приоритеты должны быть сравнимы)."""
        self._heap.append((priority, self._counter, item))
        self._counter += 1
        self._sift_up(len(self._heap) - 1)

    def pop(self):
        """Извлечь элемент с наименьшим приоритетом. EmptyStructureError, если пусто."""
        if not self._heap:
            raise EmptyStructureError("pop из пустой очереди с приоритетом")
        heap = self._heap
        # меняем корень с последним, убираем последний и восстанавливаем кучу
        heap[0], heap[-1] = heap[-1], heap[0]
        _, _, item = heap.pop()
        if heap:
            self._sift_down(0)
        return item

    def peek(self):
        """Посмотреть следующий элемент, не извлекая. EmptyStructureError, если пусто."""
        if not self._heap:
            raise EmptyStructureError("peek в пустой очереди с приоритетом")
        return self._heap[0][2]

    def __len__(self):
        return len(self._heap)

    def __bool__(self):
        return bool(self._heap)

    def _sift_up(self, i):
        heap = self._heap
        while i > 0:
            parent = (i - 1) // 2
            # сравниваем по (приоритет, номер добавления), так равные идут по очереди
            if heap[i][:2] < heap[parent][:2]:
                heap[i], heap[parent] = heap[parent], heap[i]
                i = parent
            else:
                break

    def _sift_down(self, i):
        heap = self._heap
        n = len(heap)
        while True:
            # ищем наименьший среди узла и двух его детей
            smallest = i
            for child in (2 * i + 1, 2 * i + 2):
                if child < n and heap[child][:2] < heap[smallest][:2]:
                    smallest = child
            if smallest == i:
                return
            heap[i], heap[smallest] = heap[smallest], heap[i]
            i = smallest
