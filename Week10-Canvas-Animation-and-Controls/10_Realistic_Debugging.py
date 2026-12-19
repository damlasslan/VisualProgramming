# %%
# Diagnose the problem. Explain the cause and fix it.
# Run only this cell; GUI examples require a desktop.
import tkinter as tk  # load Tkinter, Python's built-in GUI library, and call it tk
root = tk.Tk()  # create the main window; root is the Python object for it
c = tk.Canvas(root)  # a drawing area
c.pack()  # place it in the window
c.create_rectangle(10, 10, 80)  # draw a rectangle
root.mainloop()  # start the event loop: the window stays open and reacts until you close it
