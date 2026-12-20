import unittest
from engine import simulate


class RecoveryRegression(unittest.TestCase):
    def test_retry_4_3(self):
        r = simulate({'services': 4, 'traffic': 1, 'ticks': 1, 'failure': 1, 'recovery': 0, 'retries': 3, 'policy': 'round-robin'})
        self.assertEqual(r['attempts'], 4)
        self.assertEqual(r['success'], 0)
        self.assertEqual(r['failed'], 1)
        self.assertEqual(r['timeline'][0]['blocked'], 0)

