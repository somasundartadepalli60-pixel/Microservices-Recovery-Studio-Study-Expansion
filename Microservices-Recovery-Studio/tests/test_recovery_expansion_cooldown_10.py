import unittest
from engine import simulate


class RecoveryRegression(unittest.TestCase):
    def test_cooldown_10(self):
        r = simulate({'services': 10, 'ticks': 4, 'traffic': 31, 'failure': 1, 'recovery': 0, 'retries': 0, 'policy': 'round-robin'})
        rows = r['timeline']
        self.assertEqual(rows[0]['states'], ['open'] * 10)
        self.assertEqual(rows[1]['attempts'], 0)
        self.assertEqual(rows[2]['attempts'], 0)
        self.assertEqual(rows[1]['blocked'], 31)
        self.assertEqual(rows[2]['blocked'], 31)
        self.assertEqual(rows[3]['attempts'], 30)
        self.assertEqual(r['success'], 0)

