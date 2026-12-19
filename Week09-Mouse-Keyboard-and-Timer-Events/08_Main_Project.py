# %%
# Sensor monitoring project: Mouse Keyboard and Timer Events
# Load a library to use its functions.
import tkinter as tk
root = tk.Tk()
root.title("AID204")
# Load a library to use its functions.
import random
label = tk.Label(root)
label.pack()
readings = []
# Define a reusable function; the indented lines form its body.
def tick():
    value = random.randint(20,35)
    readings.append(value)
    label.config(text=f"{value} C | average {sum(readings)/len(readings):.1f}")
    # Schedule a callback without blocking the interface.
    root.after(1000,tick)
tick()
# Start the event loop; close the window before running another example.
root.mainloop()

