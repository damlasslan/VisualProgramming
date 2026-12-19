"""Tkinter desktop: buttons, timer, canvas and shared logic (Weeks 7, 9, 10)."""
import tkinter as tk  # Python's built-in GUI library
from core import Sensor, Store, AnomalyDetector, threshold_alert  # shared logic from core.py


class App:  # the whole desktop window as one class
    def __init__(self, root, store=None):  # build the window; tests can pass their own store
        self.root = root  # the main Tk window
        self.store = store if store is not None else Store()  # where readings are saved
        self.sensor = Sensor()  # the simulated sensor
        self.detector = AnomalyDetector()  # the trained AI model
        self.job = None  # id of the running timer, None when stopped
        root.title("Intelligent Sensor Monitoring")  # window title
        self.label = tk.Label(root, text="Press Sample to begin")  # shows the latest result
        self.label.pack()  # place the label in the window
        buttons = [("Sample", self.sample), ("Inject anomaly", lambda: self.sample(True)),  # (text, function) pairs
                   ("Start timer", self.start), ("Stop timer", self.stop)]  # continued list of buttons
        for text, action in buttons:  # create one button per pair
            tk.Button(root, text=text, command=action).pack()  # command runs on each click
        self.canvas = tk.Canvas(root, width=420, height=160, bg="white")  # area for the small line chart
        self.canvas.pack()  # place the canvas in the window
        root.protocol("WM_DELETE_WINDOW", self.close)  # run close() when the user clicks the window's X

    def sample(self, unusual=False):  # take one reading, save it and redraw
        r = self.sensor.read(unusual)  # new simulated reading
        self.store.add(r)  # save it in the database
        rule = threshold_alert(r)  # simple rule result
        ai = self.detector.unusual(r)  # AI model result
        self.label.config(text=f"{r.temperature} C | {r.humidity}% | Rule: {rule} | AI: {ai}")  # show everything in one line
        self.canvas.delete("all")  # clear the old drawing
        values = self.store.history()[-20:]  # the last 20 saved readings
        points = []  # canvas (x, y) positions
        for i, v in enumerate(values):  # i is the position, v the reading
            y = 150 - max(0, min(50, v.temperature)) * 2.8  # keep 0-50 C inside the canvas; higher means nearer the top
            points.append((10 + i * 20, y))  # 20 pixels between points
        for x, y in points:  # draw a dot for each reading
            self.canvas.create_oval(x - 3, y - 3, x + 3, y + 3, fill="blue")  # a small circle around the point
        for a, b in zip(points, points[1:]):  # pairs of neighbouring points
            self.canvas.create_line(*a, *b, fill="blue")  # join them with a line

    def tick(self):  # one timer step
        self.sample()  # take a reading
        self.job = self.root.after(1000, self.tick)  # schedule the next step in 1 second

    def start(self):  # Start timer button
        if self.job is None:  # do nothing if the timer already runs
            self.tick()  # start the first step

    def stop(self):  # Stop timer button
        if self.job is not None:  # only if a timer is running
            self.root.after_cancel(self.job)  # cancel the scheduled step
            self.job = None  # remember that the timer is stopped

    def close(self):  # called when the window closes
        self.stop()  # stop the timer first, so no step runs after the window is gone
        self.root.destroy()  # close the window


if __name__ == "__main__":  # run only when started with: python desktop.py
    root = tk.Tk()  # create the main window
    App(root)  # build the app inside it
    root.mainloop()  # start the event loop
