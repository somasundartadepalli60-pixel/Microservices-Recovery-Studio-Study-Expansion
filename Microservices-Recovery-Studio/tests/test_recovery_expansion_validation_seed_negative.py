import unittest
from engine import simulate


class RecoveryRegression(unittest.TestCase):
    def test_validation_seed_negative(self):
        with self.assertRaises(ValueError):
            simulate({'seed': -1})

