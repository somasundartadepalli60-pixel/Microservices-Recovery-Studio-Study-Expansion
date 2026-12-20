import unittest
from engine import simulate


class RecoveryRegression(unittest.TestCase):
    def test_validation_services_low(self):
        with self.assertRaises(ValueError):
            simulate({'services': 1})

