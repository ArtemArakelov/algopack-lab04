import random
import unittest

from algopack import (
    EmptyStructureError, all_generators, PriorityQueue, gcd_iterative,
    gcd_recursive, insertion_sort, merge_sort, quickselect,
)
from algopack.benchmark import run_benchmark

sorts = [insertion_sort, merge_sort]


class SortTests(unittest.TestCase):
    def test_empty(self):
        for f in sorts:
            self.assertEqual(f([]), [])

    def test_single(self):
        for f in sorts:
            self.assertEqual(f([7]), [7])

    def test_sorted_and_reversed(self):
        for f in sorts:
            self.assertEqual(f([1, 2, 3, 4]), [1, 2, 3, 4])
            self.assertEqual(f([4, 3, 2, 1]), [1, 2, 3, 4])

    def test_duplicates(self):
        for f in sorts:
            self.assertEqual(f([3, 1, 3, 1, 2, 2]), [1, 1, 2, 2, 3, 3])

    def test_negative(self):
        for f in sorts:
            self.assertEqual(f([0, -5, 3, -1, -5]), [-5, -5, -1, 0, 3])

    def test_input_not_modified(self):
        for f in sorts:
            data = [3, 1, 2]
            f(data)
            self.assertEqual(data, [3, 1, 2])

    def test_wrong_type(self):
        for f in sorts:
            with self.assertRaises(TypeError):
                f("abc")
            with self.assertRaises(TypeError):
                f(5)
            with self.assertRaises(TypeError):
                f([1, 2], key=5)
            with self.assertRaises(TypeError):
                f([1, "a"])

    def test_key(self):
        for f in sorts:
            self.assertEqual(f(["bb", "a", "ccc"], key=len), ["a", "bb", "ccc"])
            self.assertEqual(f([1, -3, 2], key=abs), [1, 2, -3])

    def test_stability(self):
        data = [(1, "a"), (0, "b"), (1, "c"), (0, "d"), (1, "e")]
        expected = [(0, "b"), (0, "d"), (1, "a"), (1, "c"), (1, "e")]
        for f in sorts:
            self.assertEqual(f(data, key=lambda p: p[0]), expected)

    def test_random_against_builtin(self):
        rng = random.Random(1)
        for _ in range(200):
            data = [rng.randint(-20, 20) for _ in range(rng.randint(0, 40))]
            for f in sorts:
                self.assertEqual(f(data), sorted(data))


class QuickselectTests(unittest.TestCase):
    def test_matches_sorted(self):
        data = [5, -1, 3, 3, 0, 9, -7]
        for k in range(len(data)):
            self.assertEqual(quickselect(data, k, seed=1), sorted(data)[k])
        self.assertEqual(data, [5, -1, 3, 3, 0, 9, -7])

    def test_key_and_errors(self):
        self.assertEqual(quickselect([-9, 2, 5], 2, key=abs), -9)
        with self.assertRaises(IndexError):
            quickselect([], 0)
        with self.assertRaises(IndexError):
            quickselect([1], 1)
        with self.assertRaises(TypeError):
            quickselect([1], "0")


class GcdTests(unittest.TestCase):
    def test_values(self):
        for f in (gcd_iterative, gcd_recursive):
            self.assertEqual(f(12, 18), 6)
            self.assertEqual(f(7, 0), 7)
            self.assertEqual(f(0, 0), 0)
            self.assertEqual(f(17, 5), 1)

    def test_same_result(self):
        rng = random.Random(2)
        for _ in range(200):
            a, b = rng.randint(0, 10**6), rng.randint(0, 10**6)
            self.assertEqual(gcd_iterative(a, b), gcd_recursive(a, b))

    def test_invalid(self):
        for f in (gcd_iterative, gcd_recursive):
            with self.assertRaises(ValueError):
                f(-1, 5)
            with self.assertRaises(TypeError):
                f(1.5, 2)
            with self.assertRaises(TypeError):
                f("a", 2)
            with self.assertRaises(TypeError):
                f(True, 2)

    def test_deep_input_within_recursion_limit(self):
        # соседние числа Фибоначчи - худший случай для Евклида
        a, b = 1, 1
        for _ in range(300):
            a, b = b, a + b
        self.assertEqual(gcd_recursive(b, a), 1)


class PriorityQueueTests(unittest.TestCase):
    def test_empty_errors(self):
        q = PriorityQueue()
        self.assertFalse(q)
        self.assertEqual(len(q), 0)
        with self.assertRaises(EmptyStructureError):
            q.pop()
        with self.assertRaises(EmptyStructureError):
            q.peek()

    def test_order_and_fifo(self):
        q = PriorityQueue()
        q.push("c", 3)
        q.push("a1", 1)
        q.push("b", 2)
        q.push("a2", 1)
        self.assertTrue(q)
        self.assertEqual(len(q), 4)
        self.assertEqual(q.peek(), "a1")
        self.assertEqual([q.pop() for _ in range(4)], ["a1", "a2", "b", "c"])
        with self.assertRaises(EmptyStructureError):
            q.pop()

    def test_random_heap_sort(self):
        rng = random.Random(3)
        values = [rng.randint(-50, 50) for _ in range(300)]
        q = PriorityQueue()
        for v in values:
            q.push(v, v)
        self.assertEqual([q.pop() for _ in values], sorted(values))


class GeneratorTests(unittest.TestCase):
    def test_reproducible(self):
        for name, gen in all_generators.items():
            self.assertEqual(gen(200, 5), gen(200, 5), name)

    def test_different_seed_differs(self):
        self.assertNotEqual(all_generators["random"](200, 1), all_generators["random"](200, 2))

    def test_shapes(self):
        n = 500
        s = all_generators["sorted"](n, 1)
        self.assertEqual(s, sorted(s))
        r = all_generators["reversed"](n, 1)
        self.assertEqual(r, sorted(r, reverse=True))
        self.assertLessEqual(len(set(all_generators["duplicates"](n, 1))), 11)
        near = all_generators["nearly_sorted"](n, 1)
        self.assertNotEqual(near, sorted(near))
        self.assertEqual(len(near), n)

    def test_empty_and_invalid(self):
        for gen in all_generators.values():
            self.assertEqual(gen(0, 1), [])
        with self.assertRaises(ValueError):
            all_generators["random"](-1, 1)


class BenchmarkTests(unittest.TestCase):
    def test_runs_and_repeats_limit(self):
        rows = run_benchmark(sizes=(10, 20), repeats=5, datasets=["random"])
        self.assertEqual(len(rows), 4)
        with self.assertRaises(ValueError):
            run_benchmark(sizes=(10,), repeats=3)


if __name__ == "__main__":
    unittest.main()
