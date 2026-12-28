import unittest

from agreement import bias, kappa, percent_agreement, to_discuss


class Tests(unittest.TestCase):
    def test_kappa_worked_example(self):
        # Both say 1: 20 items, A=1 B=0: 5, A=0 B=1: 10, both say 0: 15.
        # Observed agreement 35/50 = 0.7, chance agreement 0.5, so kappa = 0.2 / 0.5 = 0.4.
        a = [1] * 25 + [0] * 25
        b = [1] * 20 + [0] * 5 + [1] * 10 + [0] * 15
        self.assertAlmostEqual(kappa(a, b), 0.4)
        # With two categories, quadratic weights give the same value.
        self.assertAlmostEqual(kappa(a, b, "quadratic"), 0.4)

    def test_perfect_and_opposite(self):
        self.assertEqual(kappa([1, 2, 3], [1, 2, 3]), 1)
        self.assertEqual(kappa([0, 1], [1, 0]), -1)

    def test_high_agreement_can_have_no_kappa(self):
        a = [1] * 9 + [0]
        b = [1] * 10
        self.assertEqual(percent_agreement(a, b), 0.9)
        self.assertAlmostEqual(kappa(a, b), 0)

    def test_undefined_when_everyone_gives_one_score(self):
        self.assertIsNone(kappa([3, 3], [3, 3]))

    def test_quadratic_punishes_far_misses_more(self):
        a = [1, 2, 3, 4, 5]
        near, far = [1, 2, 3, 4, 4], [1, 2, 3, 4, 1]
        self.assertGreater(kappa(a, near, "quadratic"), kappa(a, far, "quadratic"))

    def test_bias_and_discussion_list(self):
        self.assertEqual(bias([1, 2], [2, 3]), 1)
        self.assertEqual(to_discuss(["x", "y"], [1, 4], [3, 5]), [("x", 1, 3)])

    def test_bad_input(self):
        for pair in (([], []), ([1], [1, 2])):
            with self.assertRaises(ValueError):
                kappa(*pair)


if __name__ == "__main__":
    unittest.main()
