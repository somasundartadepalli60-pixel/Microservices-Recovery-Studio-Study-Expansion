"""Data-driven regression suite; original source identifiers are stored in the manifest."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from studio_shared.test_loader import register_cases
from engine import simulate
import unittest


def case_0000(self, _case_values):
    config = _case_values[0]
    result = simulate(config)
    self.assertEqual(result['total'], _case_values[1])
    self.assertEqual(len(result['timeline']), _case_values[2])
    self.assertEqual(result['success'] + result['failed'], result['total'])
    for row in result['timeline']:
        self.assertEqual(sum(row['loads']), row['success'])
        self.assertTrue(all((0 <= x <= _case_values[3] for x in row['loads'])))
        self.assertEqual(row['success'] + row['failed'], _case_values[4])
        self.assertLessEqual(row['attempts'], _case_values[5])


def case_0001(self, _case_values):
    config = _case_values[0]
    result = simulate(config)
    expected = min(config['traffic'], 4)
    self.assertEqual(result['success'], expected)
    self.assertEqual(result['failed'], config['traffic'] - expected)
    self.assertEqual(result['availability'], round(100 * expected / config['traffic'], 2))
    self.assertEqual(result['timeline'][0]['success'], expected)


def case_0002(self, _case_values):
    config = _case_values[0]
    with self.assertRaises(ValueError):
        simulate(config)


def case_0003(self, _case_values):
    config = _case_values[0]
    result = simulate(config)
    row = result['timeline'][0]
    self.assertEqual(row['loads'], [config['capacity']] * config['services'])
    self.assertEqual(result['availability'], 100.0)
    self.assertEqual(row['blocked'], 0)
    self.assertEqual(row['events'], [])


def case_0004(self, _case_values):
    config = _case_values[0]
    result = simulate(config)
    row = result['timeline'][0]
    self.assertEqual(row['states'], ['open'] * config['services'])
    self.assertEqual(row['attempts'], config['services'] * 3)
    self.assertEqual(row['blocked'], 1)
    self.assertEqual(len([e for e in row['events'] if e.endswith('opened')]), config['services'])


def case_0005(self, _case_values):
    config = _case_values[0]
    result = simulate(config)
    self.assertEqual(result['success'], 0)
    self.assertEqual(result['availability'], 0.0)
    self.assertEqual(result['failed'], result['total'])
    self.assertEqual(result['timeline'][0]['up'], 0)
    self.assertEqual(len([e for e in result['timeline'][0]['events'] if e.endswith('failed')]), config['services'])
    for row in result['timeline']:
        self.assertEqual(row['up'], 0)
        self.assertNotIn('healthy', row['states'])


def case_0006(self, _case_values):
    config = _case_values[0]
    result = simulate(config)
    self.assertEqual([r['up'] for r in result['timeline']], [0, config['services']] * 3)
    self.assertIsNone(result['availability'])
    for row in result['timeline']:
        expected = 'failed' if row['tick'] % 2 else 'recovered'
        self.assertEqual(len(row['events']), config['services'])
        self.assertTrue(all((e.endswith(expected) for e in row['events'])))


def case_0007(self, _case_values):
    config = _case_values[0]
    result = simulate(config)
    self.assertEqual(result, simulate(dict(config)))
    self.assertEqual(result['config'], config)
    self.assertEqual([r['tick'] for r in result['timeline']], list(range(1, config['ticks'] + 1)))
    self.assertEqual(result['attempts'], sum((r['attempts'] for r in result['timeline'])))


def case_0008(self, _case_values):
    config = _case_values[0]
    result = simulate(config)
    row = result['timeline'][0]
    self.assertEqual(row['attempts'], config['traffic'] * (config['retries'] + 1))
    self.assertEqual(row['blocked'], 0)
    self.assertEqual(row['success'], 0)
    self.assertEqual(row['failed'], config['traffic'])


def case_0009(self, _case_values):
    config = _case_values[0]
    result = simulate(config)
    self.assertEqual(result['availability'], 100.0)
    self.assertEqual(result['failed'], 0)
    self.assertEqual(result['attempts'], result['total'])
    for row in result['timeline']:
        self.assertEqual(row['up'], config['services'])
        self.assertTrue(all((s == 'healthy' for s in row['states'])))
        self.assertEqual(row['loads'], [3] * config['services'])


def case_0010(self, _case_values):
    config = _case_values[0]
    result = simulate(config)
    self.assertEqual(result['availability'], 100.0)
    self.assertEqual(result['failed'], 0)
    self.assertEqual(result['attempts'], result['total'])
    for row in result['timeline']:
        self.assertEqual(row['up'], config['services'])
        self.assertTrue(all((s == 'healthy' for s in row['states'])))


class ConsolidatedRegression(unittest.TestCase):
    """Original test cases, one independently reported result per scenario."""
    pass

register_cases(ConsolidatedRegression, globals(), Path(__file__).with_name("consolidated_cases.json"))
