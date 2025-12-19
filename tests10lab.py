import unittest
import math
from lab10 import integrate

class TestIntegrate(unittest.TestCase):
    def test_known_integral_cos(self):
        result = integrate(math.cos, 0, math.pi / 2, n_iter=100000)
        self.assertAlmostEqual(result, 1.0, places=3)

    def test_known_integral_poly(self):
        # ∫₀² x² dx = 8/3 ≈ 2.666666...
        result = integrate(lambda x: x ** 2, 0, 2, n_iter=100000)
        self.assertAlmostEqual(result, 8 / 3, places=3)

    def test_stability_with_n_iter(self):
        r1 = integrate(math.sin, 0, math.pi, n_iter=10000)
        r2 = integrate(math.sin, 0, math.pi, n_iter=100000)
        self.assertAlmostEqual(r1, r2, places=2)

if __name__ == '__main__':
    unittest.main()