import unittest
from engine import simulate


class RecoveryRegression(unittest.TestCase):
    def test_random_seed_11(self):
        config = {'services': 6, 'traffic': 40, 'capacity': 12, 'ticks': 20, 'seed': 11, 'failure': 0.15, 'recovery': 0.4, 'retries': 2, 'policy': 'random'}
        a = simulate(config)
        b = simulate(dict(config))
        self.assertEqual(a, b)
        self.assertEqual(a['total'], 800)
        self.assertEqual(a['success'] + a['failed'], a['total'])

