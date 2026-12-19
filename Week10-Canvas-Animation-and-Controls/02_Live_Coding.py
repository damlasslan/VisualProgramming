# %%
# Draw a rectangle
# Load a library to use its functions.
import tkinter as tk
root = tk.Tk()
root.title("AID204")
canvas = tk.Canvas(root,width=300,height=150)
canvas.pack()
# Coordinates are left, top, right, bottom in pixels; y increases downward.
canvas.create_rectangle(20,20,100,80,fill="blue")
# Start the event loop; close the window before running another example.
root.mainloop()

# %%
# Draw a circle
# Load a library to use its functions.
import tkinter as tk
root = tk.Tk()
root.title("AID204")
canvas = tk.Canvas(root)
canvas.pack()
canvas.create_oval(20,20,80,80,fill="green")
# Start the event loop; close the window before running another example.
root.mainloop()

# %%
# Move an object
# Load a library to use its functions.
import tkinter as tk
root = tk.Tk()
root.title("AID204")
canvas = tk.Canvas(root)
canvas.pack()
# create_oval returns an item ID used to move or update the shape.
item = canvas.create_oval(20,20,60,60)
tk.Button(root,text="Move",command=lambda: canvas.move(item,10,0)).pack()
# Start the event loop; close the window before running another example.
root.mainloop()

# %%
# Animate a shape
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
tick()
# Start the event loop; close the window before running another example.
root.mainloop()

# %%
# Checkbox
# Load a library to use its functions.
import tkinter as tk
root = tk.Tk()
root.title("AID204")
# BooleanVar links a Python-accessible value to a Tkinter widget.
enabled = tk.BooleanVar(value=True)
tk.Checkbutton(root,text="Alerts",variable=enabled).pack()
# Start the event loop; close the window before running another example.
root.mainloop()


# %%
# Radiobutton widgets share a variable: only one option can be selected.
import tkinter as tk
root = tk.Tk()
unit = tk.StringVar(value="C")
tk.Radiobutton(root, text="Celsius", variable=unit, value="C").pack()
tk.Radiobutton(root, text="Fahrenheit", variable=unit, value="F").pack()
root.mainloop()
