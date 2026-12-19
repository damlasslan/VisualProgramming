# %%
# A lambda is a short anonymous function. Here it accepts one argument.
show = lambda value: print(value)  # a lambda is a one-line function without a name
show(25)  # call it like any function
# An f-string inserts expressions inside braces.
value = 25  # a reading
print(f"Reading: {value}")  # an f-string puts the value into the text

# %%
# Mouse click
import tkinter as tk  # load Tkinter, Python's built-in GUI library, and call it tk
root = tk.Tk()  # create the main window; root is the Python object for it
root.title("AID204")  # text in the window's title bar
label = tk.Label(root,text="Click here")  # a label that will react to the mouse
label.pack()  # place the label in the window
def click(event):  # an event handler: Tkinter passes an event object with details
    label.config(text=f"{event.x}, {event.y}")  # event.x and event.y are the mouse position inside the label
# bind connects an event pattern to a callback; event.x/y are local coordinates.
label.bind("<Button-1>",click)  # bind connects an event (left mouse click) to a function
root.mainloop()  # start the event loop: the window stays open and reacts until you close it

# %%
# Mouse movement
import tkinter as tk  # load Tkinter, Python's built-in GUI library, and call it tk
root = tk.Tk()  # create the main window; root is the Python object for it
root.title("AID204")  # text in the window's title bar
label = tk.Label(root,text="Move mouse",width=30,height=5)  # a large label to move the mouse over
label.pack()  # place the label in the window
label.bind("<Motion>",lambda e: label.config(text=f"{e.x}, {e.y}"))  # <Motion> fires every time the mouse moves over the label
root.mainloop()  # start the event loop: the window stays open and reacts until you close it

# %%
# Keyboard event
import tkinter as tk  # load Tkinter, Python's built-in GUI library, and call it tk
root = tk.Tk()  # create the main window; root is the Python object for it
root.title("AID204")  # text in the window's title bar
label = tk.Label(root,text="Press a key")  # a label that will show the key name
label.pack()  # place the label in the window
# Connect an event to a callback.
root.bind("<Key>",lambda e: label.config(text=e.keysym))  # <Key> fires on any key press; e.keysym is the key's name
root.mainloop()  # start the event loop: the window stays open and reacts until you close it

# %%
# Delayed action
import tkinter as tk  # load Tkinter, Python's built-in GUI library, and call it tk
root = tk.Tk()  # create the main window; root is the Python object for it
root.title("AID204")  # text in the window's title bar
label = tk.Label(root,text="Wait")  # a label that changes after a delay
label.pack()  # place the label in the window
# Schedule a callback without blocking the interface.
root.after(1000,lambda: label.config(text="Done"))  # after(ms, function) runs the function once, 1000 ms later, without freezing the window
root.mainloop()  # start the event loop: the window stays open and reacts until you close it

# %%
# Repeating timer
import tkinter as tk  # load Tkinter, Python's built-in GUI library, and call it tk
root = tk.Tk()  # create the main window; root is the Python object for it
root.title("AID204")  # text in the window's title bar
count = 0  # the counter shown in the label
label = tk.Label(root)  # an empty label for showing results
label.pack()  # place the label in the window
def tick():  # the function that runs on every timer step
    # global allows this function to update the module-level count.
    global count  # we change the count variable defined outside the function
    count += 1  # add one to the counter
    label.config(text=count)  # show the new count
    # Schedule a callback without blocking the interface.
    # after uses milliseconds and schedules the next call without blocking.
    root.after(1000,tick)  # schedule the next tick in 1000 ms: this makes a repeating timer
tick()  # start the first tick
root.mainloop()  # start the event loop: the window stays open and reacts until you close it

