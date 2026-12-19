# %%
# Draw a rectangle
import tkinter as tk  # load Tkinter, Python's built-in GUI library, and call it tk
root = tk.Tk()  # create the main window; root is the Python object for it
root.title("AID204")  # text in the window's title bar
canvas = tk.Canvas(root,width=300,height=150)  # a Canvas is a drawing area; (0, 0) is its top-left corner
canvas.pack()  # place the canvas in the window
# Coordinates are left, top, right, bottom in pixels; y increases downward.
canvas.create_rectangle(20,20,100,80,fill="blue")  # rectangle from corner (20, 20) to corner (100, 80), filled blue
root.mainloop()  # start the event loop: the window stays open and reacts until you close it

# %%
# Draw a circle
import tkinter as tk  # load Tkinter, Python's built-in GUI library, and call it tk
root = tk.Tk()  # create the main window; root is the Python object for it
root.title("AID204")  # text in the window's title bar
canvas = tk.Canvas(root)  # a drawing area with the default size
canvas.pack()  # place the canvas in the window
canvas.create_oval(20,20,80,80,fill="green")  # an oval inside the box (20, 20)-(80, 80); a square box gives a circle
root.mainloop()  # start the event loop: the window stays open and reacts until you close it

# %%
# Move an object
import tkinter as tk  # load Tkinter, Python's built-in GUI library, and call it tk
root = tk.Tk()  # create the main window; root is the Python object for it
root.title("AID204")  # text in the window's title bar
canvas = tk.Canvas(root)  # a drawing area with the default size
canvas.pack()  # place the canvas in the window
# create_oval returns an item ID used to move or update the shape.
item = canvas.create_oval(20,20,60,60)  # create_ ... returns an id that we use to change the shape later
tk.Button(root,text="Move",command=lambda: canvas.move(item,10,0)).pack()  # move(id, dx, dy) shifts the shape 10 pixels right on each click
root.mainloop()  # start the event loop: the window stays open and reacts until you close it

# %%
# Animate a shape
import tkinter as tk  # load Tkinter, Python's built-in GUI library, and call it tk
root = tk.Tk()  # create the main window; root is the Python object for it
root.title("AID204")  # text in the window's title bar
canvas = tk.Canvas(root,width=300,height=100)  # a wide drawing area for the animation
canvas.pack()  # place the canvas in the window
item = canvas.create_oval(0,20,30,50)  # a small circle at the left edge
def tick():  # the function that runs on every timer step
    canvas.move(item,3,0)  # move the circle 3 pixels to the right
    if canvas.coords(item)[0] > 300:  # coords returns [x1, y1, x2, y2]; [0] is the left edge
        canvas.coords(item,0,20,30,50)  # past the right edge: put the circle back at the start
    # Schedule a callback without blocking the interface.
    root.after(50,tick)  # run tick again in 50 ms: about 20 frames per second
tick()  # start the first tick
root.mainloop()  # start the event loop: the window stays open and reacts until you close it

# %%
# Checkbox
import tkinter as tk  # load Tkinter, Python's built-in GUI library, and call it tk
root = tk.Tk()  # create the main window; root is the Python object for it
root.title("AID204")  # text in the window's title bar
# BooleanVar links a Python-accessible value to a Tkinter widget.
enabled = tk.BooleanVar(value=True)  # a Tkinter variable that holds True or False
tk.Checkbutton(root,text="Alerts",variable=enabled).pack()  # a checkbox linked to enabled: ticking it changes the variable
root.mainloop()  # start the event loop: the window stays open and reacts until you close it


# %%
# Radiobutton widgets share a variable: only one option can be selected.
import tkinter as tk  # load Tkinter, Python's built-in GUI library, and call it tk
root = tk.Tk()  # create the main window; root is the Python object for it
unit = tk.StringVar(value="C")  # a Tkinter variable that holds text; starts as "C"
tk.Radiobutton(root, text="Celsius", variable=unit, value="C").pack()  # choosing this button sets unit to "C"
tk.Radiobutton(root, text="Fahrenheit", variable=unit, value="F").pack()  # choosing this one sets unit to "F"; only one can be chosen
root.mainloop()  # start the event loop: the window stays open and reacts until you close it
