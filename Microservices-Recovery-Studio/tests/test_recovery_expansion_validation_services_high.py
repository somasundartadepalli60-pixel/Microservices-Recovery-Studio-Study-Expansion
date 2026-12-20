import unittest
from engine import simulate


class RecoveryRegression(unittest.TestCase):
    def test_validation_services_high(self):
        with self.assertRaises(ValueError):
            simulate({'services': 31})

