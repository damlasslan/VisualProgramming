# %%
# Predict the output or visible behavior before running: Mouse click
# Load a library to use its functions.
import tkinter as tk
root = tk.Tk()
root.title("AID204")
label = tk.Label(root,text="Click here")
label.pack()
# Define a reusable function; the indented lines form its body.
def click(event):
    label.config(text=f"{event.x}, {event.y}")
label.bind("<Button-1>",click)
# Start the event loop; close the window before running another example.
root.mainloop()

# %%
# Predict the output or visible behavior before running: Mouse movement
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
# Predict the output or visible behavior before running: Keyboard event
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

