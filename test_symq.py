import unittest
import symq as m

class T(unittest.TestCase):
    def test_span(self):
        scale = m.sym_params([-127.0, 127.0])
        self.assertAlmostEqual(scale, 1.0)
        self.assertEqual(m.sym_quantize([-127.0, 0.0, 127.0], scale), [-127, 0, 127])

    def test_zero(self):
        self.assertEqual(m.sym_params([0.0, 0.0]), 1.0)


if __name__ == "__main__":
    unittest.main()
