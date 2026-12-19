"""Unit tests for core.py. Run: python -m unittest -v test_project"""
import os  # file path helpers
import tempfile  # temporary folders that are deleted after the test
import unittest  # Python's built-in test framework (Week 4: assert, here as methods)
from core import Sensor, Store, AnomalyDetector, threshold_alert, Reading  # the code under test


class Tests(unittest.TestCase):  # every method starting with test_ is one test
    def test_storage(self):  # a saved reading comes back unchanged
        with tempfile.TemporaryDirectory() as d:  # an empty folder just for this test
            path = os.path.join(d, "test.db")  # a database file inside it
            r = Sensor(1).read()  # one reading with a fixed seed
            Store(path).add(r)  # save it
            self.assertEqual(Store(path).history(), [r])  # read everything back and compare

    def test_threshold(self):  # the simple rule
        self.assertFalse(threshold_alert(Reading("", 24, 55)))  # normal values: no alert
        self.assertTrue(threshold_alert(Reading("", 35, 55)))  # too hot: alert

    def test_model(self):  # the AI model
        model = AnomalyDetector()  # train the model
        self.assertFalse(model.unusual(Reading("", 24, 55)))  # a typical reading is normal
        self.assertTrue(model.unusual(Reading("", 40, 55)))  # a very hot reading is an anomaly

    def test_dataframe(self):  # readings turn into a pandas table
        import pandas as pd  # load pandas only for this test
        df = pd.DataFrame([Sensor(1).read().to_dict()])  # a table with one row
        self.assertEqual(len(df), 1)  # exactly one row
        self.assertIn("temperature", df.columns)  # the column exists


if __name__ == "__main__":  # run only when started directly
    unittest.main()  # run all tests
