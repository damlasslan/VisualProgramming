# %%
# Read and display input
# Load a library to use its functions.
import tkinter as tk
root = tk.Tk()
root.title("AID204")
entry = tk.Entry(root)
entry.pack()
label = tk.Label(root)
label.pack()
tk.Button(root,text="Show",command=lambda: label.config(text=entry.get())).pack()
# Start the event loop; close the window before running another example.
root.mainloop()

# %%
# Use a frame
# Load a library to use its functions.
import tkinter as tk
root = tk.Tk()
root.title("AID204")
frame = tk.Frame(root)
frame.pack()
tk.Label(frame,text="Sensor").pack()
# Start the event loop; close the window before running another example.
root.mainloop()

# %%
# Validate input
# Load a library to use its functions.
import tkinter as tk
root = tk.Tk()
root.title("AID204")
entry = tk.Entry(root)
entry.pack()
label = tk.Label(root)
label.pack()
# Define a reusable function; the indented lines form its body.
def check():
    # Attempt an operation that may fail.
    try:
        label.config(text=float(entry.get()))
    # Handle the specified exception.
    except ValueError:
        label.config(text="Invalid")
tk.Button(root,text="Check",command=check).pack()
# Start the event loop; close the window before running another example.
root.mainloop()

