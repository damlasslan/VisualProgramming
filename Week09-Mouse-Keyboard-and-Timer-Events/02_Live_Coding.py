# %%
# A lambda is a short anonymous function. Here it accepts one argument.
show = lambda value: print(value)
show(25)
# An f-string inserts expressions inside braces.
value = 25
print(f"Reading: {value}")

# %%
# Mouse click
# Load a library to use its functions.
import tkinter as tk
root = tk.Tk()
root.title("AID204")
label = tk.Label(root,text="Click here")
label.pack()
# Define a reusable function; the indented lines form its body.
def click(event):
    label.config(text=f"{event.x}, {event.y}")
# bind connects an event pattern to a callback; event.x/y are local coordinates.
label.bind("<Button-1>",click)
# Start the event loop; close the window before running another example.
root.mainloop()

# %%
# Mouse movement
# Load a library to use its functions.
import tkinter as tk
root = tk.Tk()
root.title("AID204")
label = tk.Label(root,text="Move mouse",width=30,height=5)
label.pack()
label.bind("<Motion>",lambda e: label.config(text=f"{e.x}, {e.y}"))
# Start the event loop; close the window before running another example.
root.mainloop()

# %%
# Keyboard event
# Load a library to use its functions.
import tkinter as tk
root = tk.Tk()
root.title("AID204")
label = tk.Label(root,text="Press a key")
label.pack()
# Connect an event to a callback.
root.bind("<Key>",lambda e: label.config(text=e.keysym))
# Start the event loop; close the window before running another example.
root.mainloop()

# %%
# Delayed action
# Load a library to use its functions.
import tkinter as tk
root = tk.Tk()
root.title("AID204")
label = tk.Label(root,text="Wait")
label.pack()
# Schedule a callback without blocking the interface.
root.after(1000,lambda: label.config(text="Done"))
# Start the event loop; close the window before running another example.
root.mainloop()

# %%
# Repeating timer
# Load a library to use its functions.
import tkinter as tk
root = tk.Tk()
root.title("AID204")
count = 0
label = tk.Label(root)
label.pack()
# Define a reusable function; the indented lines form its body.
def tick():
    # global allows this function to update the module-level count.
    global count
    count += 1
    label.config(text=count)
    # Schedule a callback without blocking the interface.
    # after uses milliseconds and schedules the next call without blocking.
    root.after(1000,tick)
tick()
# Start the event loop; close the window before running another example.
root.mainloop()

