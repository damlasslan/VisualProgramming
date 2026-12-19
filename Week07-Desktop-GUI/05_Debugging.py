# %%
# D1: Handle a button. Fix the undefined operation so the intended result appears.
# Load a library to use its functions.
import tkinter as tk
root = tk.Tk()
root.title("AID204")
# Define a reusable function; the indented lines form its body.
def clicked():
    label.config(text="Clicked")
label = tk.Label(root, text="Ready")
label.pack()
undefined_operation()  # BUG: restore the intended operation
# Start the event loop; close the window before running another example.
root.mainloop()

# %%
# D2: Use grid layout. Fix the undefined operation so the intended result appears.
# Load a library to use its functions.
import tkinter as tk
root = tk.Tk()
root.title("AID204")
tk.Label(root, text="Name").grid(row=0,column=0)
undefined_operation()  # BUG: restore the intended operation
# Start the event loop; close the window before running another example.
root.mainloop()

# %%
# D3: Read and display input. Fix the undefined operation so the intended result appears.
# Load a library to use its functions.
import tkinter as tk
root = tk.Tk()
root.title("AID204")
entry = tk.Entry(root)
entry.pack()
label = tk.Label(root)
label.pack()
undefined_operation()  # BUG: restore the intended operation
# Start the event loop; close the window before running another example.
root.mainloop()

