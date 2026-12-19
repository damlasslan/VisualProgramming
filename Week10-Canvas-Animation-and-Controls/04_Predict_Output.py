# %%
# Predict the output or visible behavior before running: Draw a rectangle
import tkinter as tk  # load Tkinter, Python's built-in GUI library, and call it tk
root = tk.Tk()  # create the main window; root is the Python object for it
root.title("AID204")  # text in the window's title bar
canvas = tk.Canvas(root,width=300,height=150)  # a Canvas is a drawing area; (0, 0) is its top-left corner
canvas.pack()  # place the canvas in the window
canvas.create_rectangle(20,20,100,80,fill="blue")  # rectangle from corner (20, 20) to corner (100, 80), filled blue
root.mainloop()  # start the event loop: the window stays open and reacts until you close it

# %%
# Predict the output or visible behavior before running: Draw a circle
import tkinter as tk  # load Tkinter, Python's built-in GUI library, and call it tk
root = tk.Tk()  # create the main window; root is the Python object for it
root.title("AID204")  # text in the window's title bar
canvas = tk.Canvas(root)  # a drawing area with the default size
canvas.pack()  # place the canvas in the window
canvas.create_oval(20,20,80,80,fill="green")  # an oval inside the box (20, 20)-(80, 80); a square box gives a circle
root.mainloop()  # start the event loop: the window stays open and reacts until you close it

# %%
# Predict the output or visible behavior before running: Move an object
import tkinter as tk  # load Tkinter, Python's built-in GUI library, and call it tk
root = tk.Tk()  # create the main window; root is the Python object for it
root.title("AID204")  # text in the window's title bar
canvas = tk.Canvas(root)  # a drawing area with the default size
canvas.pack()  # place the canvas in the window
item = canvas.create_oval(20,20,60,60)  # create_ ... returns an id that we use to change the shape later
tk.Button(root,text="Move",command=lambda: canvas.move(item,10,0)).pack()  # move(id, dx, dy) shifts the shape 10 pixels right on each click
root.mainloop()  # start the event loop: the window stays open and reacts until you close it

