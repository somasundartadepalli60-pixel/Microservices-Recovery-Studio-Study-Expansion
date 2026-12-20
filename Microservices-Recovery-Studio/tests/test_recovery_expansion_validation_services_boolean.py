import unittest
from engine import simulate


class RecoveryRegression(unittest.TestCase):
    def test_validation_services_boolean(self):
        with self.assertRaises(ValueError):
            simulate({'services': True})

