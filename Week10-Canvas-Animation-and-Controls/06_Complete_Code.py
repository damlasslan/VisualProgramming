# %%
# C1: Animate a shape. Complete the missing operation.
# Load a library to use its functions.
import tkinter as tk
root = tk.Tk()
root.title("AID204")
canvas = tk.Canvas(root,width=300,height=100)
canvas.pack()
item = canvas.create_oval(0,20,30,50)
# Define a reusable function; the indented lines form its body.
def tick():
    canvas.move(item,3,0)
    # Run the indented block only when the condition is true.
    if canvas.coords(item)[0] > 300:
        canvas.coords(item,0,20,30,50)
    # Schedule a callback without blocking the interface.
    root.after(50,tick)
raise RuntimeError("TODO: replace this line with the correct operation")
# Start the event loop; close the window before running another example.
root.mainloop()

# %%
# C2: Checkbox. Complete the missing operation.
# Load a library to use its functions.
import tkinter as tk
root = tk.Tk()
root.title("AID204")
enabled = tk.BooleanVar(value=True)
raise RuntimeError("TODO: replace this line with the correct operation")
# Start the event loop; close the window before running another example.
root.mainloop()

# %%
# C3: Radio buttons. Complete the missing operation.
# Load a library to use its functions.
import tkinter as tk
root = tk.Tk()
root.title("AID204")
unit = tk.StringVar(value="C")
# Repeat the indented block for each item.
for option in ["C","F"]:
    raise RuntimeError("TODO: replace this line with the correct operation")
# Start the event loop; close the window before running another example.
root.mainloop()

