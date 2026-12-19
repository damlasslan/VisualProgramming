"""Integration tests for the desktop and web apps. Run: python -m unittest -v test_apps
The desktop test needs a display (on Linux CI it runs under xvfb-run) and is skipped without one."""
import os  # file path helpers
import tempfile  # temporary folders for test databases
import unittest  # Python's built-in test framework
from core import Store, DEFAULT_DB  # the database class and the default file path

HERE = os.path.dirname(os.path.abspath(__file__))  # the Final_Project folder


def has_display():  # can Tkinter open a window here?
    try:  # opening a window fails when there is no screen
        import tkinter as tk  # load Tkinter
        tk.Tk().destroy()  # open and close a window
        return True  # it worked
    except Exception:  # no display or no Tkinter
        return False  # skip the desktop tests


@unittest.skipUnless(has_display(), "Tkinter display not available")  # skip this class without a screen
class DesktopAppTest(unittest.TestCase):  # tests for desktop.py
    def setUp(self):  # runs before each test
        import tkinter as tk  # load Tkinter
        from desktop import App  # the app class under test
        self.tmp = tempfile.TemporaryDirectory()  # an empty folder for the test database
        self.store = Store(os.path.join(self.tmp.name, "test.db"))  # keep the real readings.db untouched
        self.root = tk.Tk()  # a fresh window
        self.app = App(self.root, store=self.store)  # build the app with the test store

    def tearDown(self):  # runs after each test
        try:  # the window may already be closed
            self.app.close()  # stop the timer and close the window
        except Exception:  # ignore an already closed window
            pass  # nothing else to clean up
        self.tmp.cleanup()  # delete the test folder

    def test_sample_and_anomaly_buttons(self):  # the two sample buttons
        self.app.sample()  # same as clicking Sample
        self.app.sample(True)  # same as clicking Inject anomaly
        self.root.update()  # let Tkinter draw
        self.assertEqual(len(self.store.history()), 2)  # two readings were saved
        self.assertIn("AI:", self.app.label.cget("text"))  # the label shows the result
        self.assertTrue(self.app.canvas.find_all())  # something was drawn on the canvas

    def test_timer_start_and_stop(self):  # Start and Stop timer buttons
        self.app.start()  # start the timer
        self.assertIsNotNone(self.app.job)  # a timer is scheduled
        self.app.stop()  # stop it
        self.assertIsNone(self.app.job)  # no timer is scheduled
        count = len(self.store.history())  # readings saved so far
        self.root.after(1200, self.root.quit)  # leave the event loop after 1.2 seconds
        self.root.mainloop()  # wait longer than one timer step
        self.assertEqual(len(self.store.history()), count)  # no new reading: the timer really stopped


class WebAppTest(unittest.TestCase):  # tests for web_app.py
    def setUp(self):  # runs before each test
        try:  # Streamlit may not be installed
            from streamlit.testing.v1 import AppTest  # runs a Streamlit app without a browser
        except ImportError:  # not installed
            self.skipTest("streamlit not installed")  # skip instead of failing
        self.AppTest = AppTest  # keep it for the test method
        self.backup = None  # contents of an existing readings.db
        if os.path.exists(DEFAULT_DB):  # the user already has readings
            with open(DEFAULT_DB, "rb") as f:  # read the file as bytes
                self.backup = f.read()  # keep a copy
            os.remove(DEFAULT_DB)  # start the test with an empty database

    def tearDown(self):  # runs after each test
        if os.path.exists(DEFAULT_DB):  # the test created a database
            os.remove(DEFAULT_DB)  # remove it
        if self.backup is not None:  # there was a database before
            with open(DEFAULT_DB, "wb") as f:  # write it back
                f.write(self.backup)  # restore the user's readings

    def test_empty_then_sample(self):  # click the buttons like a user
        at = self.AppTest.from_file(os.path.join(HERE, "web_app.py"), default_timeout=60).run()  # first page load
        self.assertFalse(at.exception)  # no error on the page
        self.assertEqual(len(at.info), 1)  # the "Press Sample" hint is shown
        at.button[0].click().run()  # click Sample
        self.assertFalse(at.exception)  # still no error
        self.assertEqual(len(at.metric), 2)  # temperature and humidity tiles appear
        at.button[1].click().run()  # click Inject anomaly
        self.assertFalse(at.exception)  # still no error
        self.assertEqual(len(Store(DEFAULT_DB).history()), 2)  # two readings were saved


if __name__ == "__main__":  # run only when started directly
    unittest.main()  # run all tests
