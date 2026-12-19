# %%
# D1: Delayed action. Fix the undefined operation so the intended result appears.
# Load a library to use its functions.
import tkinter as tk
root = tk.Tk()
root.title("AID204")
label = tk.Label(root,text="Wait")
label.pack()
undefined_operation()  # BUG: restore the intended operation
# Start the event loop; close the window before running another example.
root.mainloop()

# %%
# D2: Repeating timer. Fix the undefined operation so the intended result appears.
# Load a library to use its functions.
import tkinter as tk
root = tk.Tk()
root.title("AID204")
count = 0
label = tk.Label(root)
label.pack()
# Define a reusable function; the indented lines form its body.
def tick():
    global count
    count += 1
    label.config(text=count)
    # Schedule a callback without blocking the interface.
    root.after(1000,tick)
undefined_operation()  # BUG: restore the intended operation
# Start the event loop; close the window before running another example.
root.mainloop()

# %%
# D3: Cancel a timer. Fix the undefined operation so the intended result appears.
# Load a library to use its functions.
import tkinter as tk
root = tk.Tk()
root.title("AID204")
label = tk.Label(root,text="Waiting")
label.pack()
job = root.after(5000,lambda: label.config(text="Done"))
undefined_operation()  # BUG: restore the intended operation
# Start the event loop; close the window before running another example.
root.mainloop()

