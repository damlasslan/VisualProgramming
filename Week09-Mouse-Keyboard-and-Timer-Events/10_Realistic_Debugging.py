# %%
# Diagnose the problem. Explain the cause and fix it.
# Run only this cell; GUI examples require a desktop.
import tkinter as tk  # load Tkinter, Python's built-in GUI library, and call it tk
root = tk.Tk()  # create the main window; root is the Python object for it
def tick():  # the function that runs on every timer step
    print("Tick")  # print a message on each tick
root.after(1000, tick())  # schedule tick to run after 1000 ms
root.mainloop()  # start the event loop: the window stays open and reacts until you close it
