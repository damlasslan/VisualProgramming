"""Tkinter desktop: buttons, timer, canvas and shared logic."""
import tkinter as tk
from core import Sensor, Store, AnomalyDetector, threshold_alert

class App:
    def __init__(self, root, store=None):
        self.root = root
        self.store = store if store is not None else Store()
        self.sensor = Sensor()
        self.detector = AnomalyDetector()
        self.job = None
        root.title('Intelligent Sensor Monitoring')
        self.label = tk.Label(root, text='Press Sample to begin')
        self.label.pack()
        for text, action in [('Sample', self.sample), ('Inject anomaly', lambda: self.sample(True)), ('Start timer', self.start), ('Stop timer', self.stop)]:
            tk.Button(root, text=text, command=action).pack()
        self.canvas = tk.Canvas(root, width=420, height=160, bg='white')
        self.canvas.pack()
        root.protocol('WM_DELETE_WINDOW', self.close)

    def sample(self, unusual=False):
        r = self.sensor.read(unusual)
        self.store.add(r)
        self.label.config(text=f'{r.temperature} C | {r.humidity}% | Rule: {threshold_alert(r)} | AI: {self.detector.unusual(r)}')
        self.canvas.delete('all')
        values = self.store.history()[-20:]
        points = [(10+i*20, 150-max(0,min(50,v.temperature))*2.8) for i,v in enumerate(values)]
        for x,y in points:
            self.canvas.create_oval(x-3,y-3,x+3,y+3,fill='blue')
        for a,b in zip(points,points[1:]):
            self.canvas.create_line(*a,*b,fill='blue')

    def tick(self):
        self.sample()
        self.job = self.root.after(1000, self.tick)

    def start(self):
        if self.job is None:
            self.tick()

    def stop(self):
        if self.job is not None:
            self.root.after_cancel(self.job)
            self.job = None

    def close(self):
        self.stop()
        self.root.destroy()

if __name__ == '__main__':
    root = tk.Tk()
    App(root)
    root.mainloop()
