import unittest
from engine import simulate


class RecoveryRegression(unittest.TestCase):
    def test_validation_traffic_negative(self):
        with self.assertRaises(ValueError):
            simulate({'traffic': -1})

