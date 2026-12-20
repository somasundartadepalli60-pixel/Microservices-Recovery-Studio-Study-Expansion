import unittest
from engine import simulate


class RecoveryRegression(unittest.TestCase):
    def test_configuration_11(self):
        config = {'services': 5, 'ticks': 10, 'traffic': 25, 'capacity': 8, 'failure': 0.2, 'recovery': 0.5, 'seed': 11}
        original = dict(config)
        r = simulate(config)
        self.assertEqual(config, original)
        self.assertEqual(r['config'], original)
        self.assertEqual(r, simulate(dict(original)))

