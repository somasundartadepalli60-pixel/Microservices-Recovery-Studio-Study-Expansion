import unittest
from engine import simulate


class RecoveryRegression(unittest.TestCase):
    def test_circuit_open_9(self):
        r = simulate({'services': 9, 'ticks': 1, 'traffic': 28, 'failure': 1, 'recovery': 0, 'retries': 0, 'policy': 'round-robin'})
        row = r['timeline'][0]
        self.assertEqual(row['states'], ['open'] * 9)
        self.assertEqual(row['attempts'], 27)
        self.assertEqual(row['blocked'], 1)
        self.assertEqual(row['success'], 0)
        self.assertEqual(len([e for e in row['events'] if e.endswith('opened')]), 9)

