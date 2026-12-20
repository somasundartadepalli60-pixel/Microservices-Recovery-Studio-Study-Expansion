import unittest
from engine import simulate


class RecoveryRegression(unittest.TestCase):
    def test_availability_4(self):
        r = simulate({'services': 2, 'capacity': 3, 'traffic': 4, 'ticks': 1, 'failure': 0, 'retries': 0, 'policy': 'round-robin'})
        self.assertEqual(r['success'], 4)
        self.assertEqual(r['failed'], 0)
        self.assertEqual(r['availability'], 100.0)

