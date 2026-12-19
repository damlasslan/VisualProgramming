# %%
# Sensor monitoring project: Mouse Keyboard and Timer Events
import tkinter as tk  # load Tkinter, Python's built-in GUI library, and call it tk
root = tk.Tk()  # create the main window; root is the Python object for it
root.title("AID204")  # text in the window's title bar
import random  # load the module for random numbers
label = tk.Label(root)  # an empty label for showing results
label.pack()  # place the label in the window
readings = []  # all readings collected so far
def tick():  # the function that runs on every timer step
    value = random.randint(20,35)  # a simulated temperature reading
    readings.append(value)  # store the reading
    label.config(text=f"{value} C | average {sum(readings)/len(readings):.1f}")  # :.1f shows the average with one decimal
    # Schedule a callback without blocking the interface.
    root.after(1000,tick)  # schedule the next tick in 1000 ms: this makes a repeating timer
tick()  # start the first tick
root.mainloop()  # start the event loop: the window stays open and reacts until you close it

