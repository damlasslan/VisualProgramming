# %%
# Sensor monitoring project: Canvas Animation and Controls
# Load a library to use its functions.
import tkinter as tk
root = tk.Tk()
root.title("AID204")
# Load a library to use its functions.
import random
canvas = tk.Canvas(root,width=320,height=180)
canvas.pack()
limit = tk.Scale(root,from_=20,to=40,orient="horizontal")
limit.set(30)
limit.pack()
readings = []
# Define a reusable function; the indented lines form its body.
def tick():
    readings.append(random.randint(20,35))
    del readings[:-20]
    canvas.delete("all")
    # Repeat the indented block for each item.
    for i,value in enumerate(readings):
        canvas.create_rectangle(i*16,180-value*4,i*16+12,180,fill="red" if value>limit.get() else "green")
    # Schedule a callback without blocking the interface.
    root.after(1000,tick)
tick()
# Start the event loop; close the window before running another example.
root.mainloop()

