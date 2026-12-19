# %%
# C1: Delayed action. Complete the missing operation.
# Load a library to use its functions.
import tkinter as tk
root = tk.Tk()
root.title("AID204")
label = tk.Label(root,text="Wait")
label.pack()
raise RuntimeError("TODO: replace this line with the correct operation")
# Start the event loop; close the window before running another example.
root.mainloop()

# %%
# C2: Repeating timer. Complete the missing operation.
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
raise RuntimeError("TODO: replace this line with the correct operation")
# Start the event loop; close the window before running another example.
root.mainloop()

# %%
# C3: Cancel a timer. Complete the missing operation.
# Load a library to use its functions.
import tkinter as tk
root = tk.Tk()
root.title("AID204")
label = tk.Label(root,text="Waiting")
label.pack()
job = root.after(5000,lambda: label.config(text="Done"))
raise RuntimeError("TODO: replace this line with the correct operation")
# Start the event loop; close the window before running another example.
root.mainloop()

