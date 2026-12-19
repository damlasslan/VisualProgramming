# %%
# Predict the output or visible behavior before running: Mouse click
import tkinter as tk  # load Tkinter, Python's built-in GUI library, and call it tk
root = tk.Tk()  # create the main window; root is the Python object for it
root.title("AID204")  # text in the window's title bar
label = tk.Label(root,text="Click here")  # a label that will react to the mouse
label.pack()  # place the label in the window
def click(event):  # an event handler: Tkinter passes an event object with details
    label.config(text=f"{event.x}, {event.y}")  # event.x and event.y are the mouse position inside the label
label.bind("<Button-1>",click)  # bind connects an event (left mouse click) to a function
root.mainloop()  # start the event loop: the window stays open and reacts until you close it

# %%
# Predict the output or visible behavior before running: Mouse movement
import tkinter as tk  # load Tkinter, Python's built-in GUI library, and call it tk
root = tk.Tk()  # create the main window; root is the Python object for it
root.title("AID204")  # text in the window's title bar
label = tk.Label(root,text="Move mouse",width=30,height=5)  # a large label to move the mouse over
label.pack()  # place the label in the window
label.bind("<Motion>",lambda e: label.config(text=f"{e.x}, {e.y}"))  # <Motion> fires every time the mouse moves over the label
root.mainloop()  # start the event loop: the window stays open and reacts until you close it

# %%
# Predict the output or visible behavior before running: Keyboard event
import tkinter as tk  # load Tkinter, Python's built-in GUI library, and call it tk
root = tk.Tk()  # create the main window; root is the Python object for it
root.title("AID204")  # text in the window's title bar
label = tk.Label(root,text="Press a key")  # a label that will show the key name
label.pack()  # place the label in the window
# Connect an event to a callback.
root.bind("<Key>",lambda e: label.config(text=e.keysym))  # <Key> fires on any key press; e.keysym is the key's name
root.mainloop()  # start the event loop: the window stays open and reacts until you close it

