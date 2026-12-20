import unittest
from engine import simulate


class RecoveryRegression(unittest.TestCase):
    def test_circuit_open_4(self):
        r = simulate({'services': 4, 'ticks': 1, 'traffic': 13, 'failure': 1, 'recovery': 0, 'retries': 0, 'policy': 'round-robin'})
        row = r['timeline'][0]
        self.assertEqual(row['states'], ['open'] * 4)
        self.assertEqual(row['attempts'], 12)
        self.assertEqual(row['blocked'], 1)
        self.assertEqual(row['success'], 0)
        self.assertEqual(len([e for e in row['events'] if e.endswith('opened')]), 4)

