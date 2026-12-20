import unittest
from engine import simulate


class RecoveryRegression(unittest.TestCase):
    def test_cooldown_5(self):
        r = simulate({'services': 5, 'ticks': 4, 'traffic': 16, 'failure': 1, 'recovery': 0, 'retries': 0, 'policy': 'round-robin'})
        rows = r['timeline']
        self.assertEqual(rows[0]['states'], ['open'] * 5)
        self.assertEqual(rows[1]['attempts'], 0)
        self.assertEqual(rows[2]['attempts'], 0)
        self.assertEqual(rows[1]['blocked'], 16)
        self.assertEqual(rows[2]['blocked'], 16)
        self.assertEqual(rows[3]['attempts'], 15)
        self.assertEqual(r['success'], 0)

