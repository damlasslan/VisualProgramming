# %%
# Sensor monitoring project: Canvas Animation and Controls
import tkinter as tk  # load Tkinter, Python's built-in GUI library, and call it tk
root = tk.Tk()  # create the main window; root is the Python object for it
root.title("AID204")  # text in the window's title bar
import random  # load the module for random numbers
canvas = tk.Canvas(root,width=320,height=180)  # a drawing area for the bar chart
canvas.pack()  # place the canvas in the window
limit = tk.Scale(root,from_=20,to=40,orient="horizontal")  # a slider for the alert limit
limit.set(30)  # start the slider at 30
limit.pack()  # place the slider in the window
readings = []  # all readings collected so far
def tick():  # the function that runs on every timer step
    readings.append(random.randint(20,35))  # add a simulated reading
    del readings[:-20]  # keep only the last 20 readings
    canvas.delete("all")  # clear the canvas before drawing again
    for i,value in enumerate(readings):  # enumerate gives the position i and the value together
        canvas.create_rectangle(i*16,180-value*4,i*16+12,180,fill="red" if value>limit.get() else "green")  # one bar per reading: red above the slider's limit, green otherwise
    # Schedule a callback without blocking the interface.
    root.after(1000,tick)  # schedule the next tick in 1000 ms: this makes a repeating timer
tick()  # start the first tick
root.mainloop()  # start the event loop: the window stays open and reacts until you close it

