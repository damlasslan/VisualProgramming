# %%
# Cancel a timer
# Load a library to use its functions.
import tkinter as tk
root = tk.Tk()
root.title("AID204")
label = tk.Label(root,text="Waiting")
label.pack()
job = root.after(5000,lambda: label.config(text="Done"))
tk.Button(root,text="Cancel",command=lambda: root.after_cancel(job)).pack()
# Start the event loop; close the window before running another example.
root.mainloop()

# %%
# Keyboard shortcut
# Load a library to use its functions.
import tkinter as tk
root = tk.Tk()
root.title("AID204")
# Connect an event to a callback.
root.bind("<Escape>",lambda e: root.destroy())
tk.Label(root,text="Escape closes window").pack()
# Start the event loop; close the window before running another example.
root.mainloop()

# %%
# Simulate a reading
# Load a library to use its functions.
import tkinter as tk
root = tk.Tk()
root.title("AID204")
# Load a library to use its functions.
import random
label = tk.Label(root)
label.pack()
# Define a reusable function; the indented lines form its body.
def tick():
    label.config(text=random.randint(20,35))
    # Schedule a callback without blocking the interface.
    root.after(1000,tick)
tick()
# Start the event loop; close the window before running another example.
root.mainloop()

