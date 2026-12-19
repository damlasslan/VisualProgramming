# %%
# Predict the output or visible behavior before running: Create a window
# Load a library to use its functions.
import tkinter as tk
root = tk.Tk()
root.title("AID204")
root.geometry("300x180")
# Start the event loop; close the window before running another example.
root.mainloop()

# %%
# Predict the output or visible behavior before running: Show a label
# Load a library to use its functions.
import tkinter as tk
root = tk.Tk()
root.title("AID204")
tk.Label(root, text="Hello").pack()
# Start the event loop; close the window before running another example.
root.mainloop()

# %%
# Predict the output or visible behavior before running: Read an entry
# Load a library to use its functions.
import tkinter as tk
root = tk.Tk()
root.title("AID204")
entry = tk.Entry(root)
entry.pack()
# Start the event loop; close the window before running another example.
root.mainloop()

