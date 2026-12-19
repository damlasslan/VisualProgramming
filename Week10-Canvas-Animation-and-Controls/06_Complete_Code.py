# %%
# C1: Animate a shape. Complete the missing operation.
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
raise RuntimeError("TODO: replace this line with the correct operation")  # placeholder: replace this line with your code
root.mainloop()  # start the event loop: the window stays open and reacts until you close it

# %%
# C2: Checkbox. Complete the missing operation.
import tkinter as tk  # load Tkinter, Python's built-in GUI library, and call it tk
root = tk.Tk()  # create the main window; root is the Python object for it
root.title("AID204")  # text in the window's title bar
enabled = tk.BooleanVar(value=True)  # a Tkinter variable that holds True or False
raise RuntimeError("TODO: replace this line with the correct operation")  # placeholder: replace this line with your code
root.mainloop()  # start the event loop: the window stays open and reacts until you close it

# %%
# C3: Radio buttons. Complete the missing operation.
import tkinter as tk  # load Tkinter, Python's built-in GUI library, and call it tk
root = tk.Tk()  # create the main window; root is the Python object for it
root.title("AID204")  # text in the window's title bar
unit = tk.StringVar(value="C")  # a Tkinter variable that holds text; starts as "C"
for option in ["C","F"]:  # create one radio button for each option
    raise RuntimeError("TODO: replace this line with the correct operation")  # placeholder: replace this line with your code
root.mainloop()  # start the event loop: the window stays open and reacts until you close it

