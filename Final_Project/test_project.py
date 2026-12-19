import tempfile
import unittest
from pathlib import Path
from core import Sensor, Store, AnomalyDetector, threshold_alert, Reading

class Tests(unittest.TestCase):
    def test_storage(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d)/'test.db'
            r = Sensor(1).read()
            Store(path).add(r)
            self.assertEqual(Store(path).history(), [r])
    def test_threshold(self):
        self.assertFalse(threshold_alert(Reading('',24,55)))
        self.assertTrue(threshold_alert(Reading('',35,55)))
    def test_model(self):
        model = AnomalyDetector()
        self.assertFalse(model.unusual(Reading('',24,55)))
        self.assertTrue(model.unusual(Reading('',40,55)))
    def test_dataframe(self):
        import pandas as pd
        from dataclasses import asdict
        df = pd.DataFrame([asdict(Sensor(1).read())])
        self.assertEqual(len(df),1)
        self.assertIn('temperature',df.columns)

if __name__ == '__main__':
    unittest.main()
