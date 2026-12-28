import math
import unittest

from tools.vibration_demo import peak_hz, rms_ac, synthetic_run


class DemoTests(unittest.TestCase):
    def test_dc_removed(self):
        self.assertAlmostEqual(rms_ac([1.0] * 100), 0.0)
        self.assertIsNone(peak_hz([1.0] * 100, 200))

    def test_known_tone(self):
        values = [1 + 0.2 * math.sin(2 * math.pi * 25 * i / 200) for i in range(400)]
        self.assertAlmostEqual(rms_ac(values), 0.2 / math.sqrt(2))
        self.assertAlmostEqual(peak_hz(values, 200), 25)

    def test_demo(self):
        stationary = [row[2] for row in synthetic_run("stationary")]
        running = [row[2] for row in synthetic_run("running_demo")]
        self.assertGreater(rms_ac(running), rms_ac(stationary))
        self.assertEqual(peak_hz(running, 200), 25)


if __name__ == "__main__":
    unittest.main()
