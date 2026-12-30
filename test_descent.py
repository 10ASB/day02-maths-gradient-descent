"""Run python -m unittest test_descent. Requires only the standard library."""
import unittest
from learning_rates import descent


class DescentTests(unittest.TestCase):
    def test_matches_exact_quadratic_solution(self):
        # Both coordinates shrink by the same factor on each update.
        for rate in (0, .001, .01, .5, .9, 1., 1.5):
            for steps in (0, 1, 10, 50):
                with self.subTest(rate=rate, steps=steps):
                    expected = 25 * (1 - 2*rate)**(2*steps)
                    self.assertAlmostEqual(descent(rate, steps), expected,
                                           delta=1e-12 * max(1, expected))

    def test_stability_boundary(self):
        self.assertLess(descent(.99, 20), 25)
        self.assertEqual(descent(1., 20), 25)
        self.assertGreater(descent(1.01, 20), 25)


    def test_invalid_optimization_inputs(self):
        for rate, steps in [(-.01, 1), (float("nan"), 1), (float("inf"), 1),
                            (.1, -1), (.1, 2.5)]:
            with self.subTest(rate=rate, steps=steps), self.assertRaises(ValueError):
                descent(rate, steps)

    def test_divergence_reports_first_overflow(self):
        # Loss is 25 * 4**steps at this learning rate.
        self.assertGreater(descent(1.5, 509), 0)
        with self.assertRaisesRegex(OverflowError, "step 510"):
            descent(1.5, 1000)

if __name__ == '__main__':
    unittest.main()
