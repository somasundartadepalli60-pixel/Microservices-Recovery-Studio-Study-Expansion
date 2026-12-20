import unittest
from engine import simulate


class RecoveryRegression(unittest.TestCase):
    def test_validation_seed_high(self):
        with self.assertRaises(ValueError):
            simulate({'seed': 1000001})

