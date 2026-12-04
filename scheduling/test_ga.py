"""Tests for the standalone two-core example."""
import contextlib
import io
import itertools
import unittest

from ga_demo import TIMES, loads, makespan, search


def run(seed, generations=25):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        plan = search(seed, generations=generations)
    return plan, buf.getvalue()


class TestScheduling(unittest.TestCase):
    def test_example_assignments(self):
        self.assertEqual(loads((1, 1, 2, 2)), (11, 7))
        self.assertEqual(loads((1, 2, 2, 1)), (9, 9))

    def test_all_assignments_conserve_work_and_core_symmetry(self):
        for x in itertools.product((1, 2), repeat=len(TIMES)):
            self.assertEqual(sum(loads(x)), sum(TIMES))
            self.assertEqual(makespan(x), makespan(tuple(3 - core for core in x)))

    def test_exact_optima(self):
        costs = {x: makespan(x) for x in itertools.product((1, 2), repeat=4)}
        self.assertEqual(min(costs.values()), 9)
        self.assertEqual({x for x, t in costs.items() if t == 9},
                         {(1, 2, 2, 1), (2, 1, 1, 2)})

    def test_seed_replay(self):
        for seed in (7, 19):
            result = run(seed)
            self.assertEqual(result, run(seed))
            self.assertEqual(makespan(result[0]), 9)

    def test_zero_generation_budget(self):
        initial, trace = run(7, generations=0)
        self.assertEqual(len(trace.splitlines()), 1)
        self.assertLessEqual(makespan(run(7)[0]), makespan(initial))


if __name__ == "__main__":
    unittest.main()

