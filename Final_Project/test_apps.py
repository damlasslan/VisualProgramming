"""Integration tests for the desktop and web apps.

Run: python -m unittest -v test_apps
The desktop test needs a display (on Linux CI it runs under xvfb-run);
it is skipped when no display is available.
"""
import os
import tempfile
import unittest
from pathlib import Path

from core import Store

HERE = Path(__file__).parent


def _has_display():
    try:
        import tkinter as tk
        tk.Tk().destroy()
        return True
    except Exception:
        return False


@unittest.skipUnless(_has_display(), "Tkinter display not available")
class DesktopAppTest(unittest.TestCase):
    def setUp(self):
        import tkinter as tk
        from desktop import App
        self.tmp = tempfile.TemporaryDirectory()
        self.store = Store(Path(self.tmp.name) / "test.db")
        self.root = tk.Tk()
        self.app = App(self.root, store=self.store)

    def tearDown(self):
        try:
            self.app.close()
        except Exception:
            pass
        self.tmp.cleanup()

    def test_sample_and_anomaly_buttons(self):
        self.app.sample()
        self.app.sample(True)
        self.root.update()
        self.assertEqual(len(self.store.history()), 2)
        self.assertIn("AI:", self.app.label.cget("text"))
        self.assertTrue(self.app.canvas.find_all())

    def test_timer_start_and_stop(self):
        self.app.start()
        self.assertIsNotNone(self.app.job)
        self.app.stop()
        self.assertIsNone(self.app.job)
        count = len(self.store.history())
        self.root.after(1200, self.root.quit)
        self.root.mainloop()
        self.assertEqual(len(self.store.history()), count)


class WebAppTest(unittest.TestCase):
    def setUp(self):
        try:
            from streamlit.testing.v1 import AppTest
        except ImportError:
            self.skipTest("streamlit not installed")
        self.AppTest = AppTest
        # web_app.py uses readings.db next to core.py; keep a backup so tests leave it unchanged.
        self.db = HERE / "readings.db"
        self.backup = self.db.read_bytes() if self.db.exists() else None
        if self.db.exists():
            self.db.unlink()

    def tearDown(self):
        if self.db.exists():
            self.db.unlink()
        if self.backup is not None:
            self.db.write_bytes(self.backup)

    def test_empty_then_sample(self):
        at = self.AppTest.from_file(str(HERE / "web_app.py"), default_timeout=60).run()
        self.assertFalse(at.exception)
        self.assertEqual(len(at.info), 1)
        at.button[0].click().run()
        self.assertFalse(at.exception)
        self.assertEqual(len(at.metric), 2)
        at.button[1].click().run()
        self.assertFalse(at.exception)
        self.assertEqual(len(Store(self.db).history()), 2)


if __name__ == "__main__":
    unittest.main()
