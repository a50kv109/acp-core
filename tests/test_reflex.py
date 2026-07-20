"""
Validation and regression suites for ACP-Core.
"""
import unittest
from src.core.reflex import ReflexEngine, EngineeringState

class TestReflexEngine(unittest.TestCase):
    def setUp(self):
        self.engine = ReflexEngine()

    def test_maintain_state(self):
        state = EngineeringState(effort=0.5, velocity=0.5, wear=0.2, stability=0.9)
        report = self.engine.evaluate(state)
        self.assertEqual(report['decision'], 'MAINTAIN')
        self.assertEqual(report['trust'], 1.0)

    def test_emergency_stop(self):
        state = EngineeringState(effort=0.5, velocity=0.5, wear=0.9, stability=0.9)
        report = self.engine.evaluate(state)
        self.assertEqual(report['decision'], 'EMERGENCY_STOP')

    def test_throttle(self):
        state = EngineeringState(effort=0.95, velocity=0.5, wear=0.2, stability=0.9)
        report = self.engine.evaluate(state)
        self.assertEqual(report['decision'], 'THROTTLE')

if __name__ == '__main__':
    unittest.main()
