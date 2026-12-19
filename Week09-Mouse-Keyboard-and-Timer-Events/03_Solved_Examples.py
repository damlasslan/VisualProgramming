# %%
# Cancel a timer
import tkinter as tk  # load Tkinter, Python's built-in GUI library, and call it tk
root = tk.Tk()  # create the main window; root is the Python object for it
root.title("AID204")  # text in the window's title bar
label = tk.Label(root,text="Waiting")  # a label that will change after 5 seconds
label.pack()  # place the label in the window
job = root.after(5000,lambda: label.config(text="Done"))  # after() returns an id that we can use to cancel the timer
tk.Button(root,text="Cancel",command=lambda: root.after_cancel(job)).pack()  # after_cancel stops the scheduled timer before it runs
root.mainloop()  # start the event loop: the window stays open and reacts until you close it

# %%
# Keyboard shortcut
import tkinter as tk  # load Tkinter, Python's built-in GUI library, and call it tk
root = tk.Tk()  # create the main window; root is the Python object for it
root.title("AID204")  # text in the window's title bar
# Connect an event to a callback.
root.bind("<Escape>",lambda e: root.destroy())  # pressing Esc closes the window
tk.Label(root,text="Escape closes window").pack()  # a hint for the user
root.mainloop()  # start the event loop: the window stays open and reacts until you close it

# %%
# Simulate a reading
import tkinter as tk  # load Tkinter, Python's built-in GUI library, and call it tk
root = tk.Tk()  # create the main window; root is the Python object for it
root.title("AID204")  # text in the window's title bar
import random  # load the module for random numbers
label = tk.Label(root)  # an empty label for showing results
label.pack()  # place the label in the window
def tick():  # the function that runs on every timer step
    label.config(text=random.randint(20,35))  # show a random whole number from 20 to 35
    # Schedule a callback without blocking the interface.
    root.after(1000,tick)  # schedule the next tick in 1000 ms: this makes a repeating timer
tick()  # start the first tick
root.mainloop()  # start the event loop: the window stays open and reacts until you close it

