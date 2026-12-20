import unittest
from engine import simulate


class RecoveryRegression(unittest.TestCase):
    def test_validation_ticks_zero(self):
        with self.assertRaises(ValueError):
            simulate({'ticks': 0})

