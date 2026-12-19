# %%
# Create a window
# Load a library to use its functions.
import tkinter as tk
# Tk creates the main window; root is its Python object.
root = tk.Tk()
root.title("AID204")
root.geometry("300x180")
# Start the event loop; close the window before running another example.
root.mainloop()

# %%
# Show a label
# Load a library to use its functions.
import tkinter as tk
# Tk creates the main window; root is its Python object.
root = tk.Tk()
root.title("AID204")
# Label displays text; pack arranges the widget inside its parent.
tk.Label(root, text="Hello").pack()
# Start the event loop; close the window before running another example.
root.mainloop()

# %%
# Read an entry
# Load a library to use its functions.
import tkinter as tk
# Tk creates the main window; root is its Python object.
root = tk.Tk()
root.title("AID204")
# Entry is a single-line text input widget.
entry = tk.Entry(root)
entry.pack()
# get() reads the current text. A callback runs when the button is clicked.
def show_entry():
    print(entry.get())
tk.Button(root, text="Read", command=show_entry).pack()
# Start the event loop; close the window before running another example.
root.mainloop()

# %%
# Handle a button
# Load a library to use its functions.
import tkinter as tk
# Tk creates the main window; root is its Python object.
root = tk.Tk()
root.title("AID204")
# Define a reusable function; the indented lines form its body.
def clicked():
    label.config(text="Clicked")
label = tk.Label(root, text="Ready")
label.pack()
# Pass the function itself, not clicked(), so it runs on a button press.
tk.Button(root, text="Go", command=clicked).pack()
# Start the event loop; close the window before running another example.
root.mainloop()

# %%
# Use grid layout
# Load a library to use its functions.
import tkinter as tk
# Tk creates the main window; root is its Python object.
root = tk.Tk()
root.title("AID204")
# grid arranges widgets in rows and columns; do not mix grid and pack in one parent.
tk.Label(root, text="Name").grid(row=0,column=0)
tk.Entry(root).grid(row=0,column=1)
# Start the event loop; close the window before running another example.
root.mainloop()

