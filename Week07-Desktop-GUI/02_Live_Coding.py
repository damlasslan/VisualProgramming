# %%
# Create a window
import tkinter as tk  # load Tkinter, Python's built-in GUI library, and call it tk
root = tk.Tk()  # create the main window; root is the Python object for it
root.title("AID204")  # text in the window's title bar
root.geometry("300x180")  # window size: 300 pixels wide, 180 high
root.mainloop()  # start the event loop: the window stays open and reacts until you close it

# %%
# Show a label
import tkinter as tk  # load Tkinter, Python's built-in GUI library, and call it tk
root = tk.Tk()  # create the main window; root is the Python object for it
root.title("AID204")  # text in the window's title bar
# Label displays text; pack arranges the widget inside its parent.
tk.Label(root, text="Hello").pack()  # create a text label inside root; pack() places it in the window
root.mainloop()  # start the event loop: the window stays open and reacts until you close it

# %%
# Read an entry
import tkinter as tk  # load Tkinter, Python's built-in GUI library, and call it tk
root = tk.Tk()  # create the main window; root is the Python object for it
root.title("AID204")  # text in the window's title bar
# Entry is a single-line text input widget.
entry = tk.Entry(root)  # a one-line text box
entry.pack()  # place the text box in the window
# get() reads the current text. A callback runs when the button is clicked.
def show_entry():  # the function the button will call
    print(entry.get())  # get() returns the text currently in the box
tk.Button(root, text="Read", command=show_entry).pack()  # a button; command is the function to call on a click (no parentheses)
root.mainloop()  # start the event loop: the window stays open and reacts until you close it

# %%
# Handle a button
import tkinter as tk  # load Tkinter, Python's built-in GUI library, and call it tk
root = tk.Tk()  # create the main window; root is the Python object for it
root.title("AID204")  # text in the window's title bar
def clicked():  # the function the button will call
    label.config(text="Clicked")  # config changes a widget option after it was created
label = tk.Label(root, text="Ready")  # a label we keep in a variable so we can change it later
label.pack()  # place the label in the window
# Pass the function itself, not clicked(), so it runs on a button press.
tk.Button(root, text="Go", command=clicked).pack()  # pass the function name; Tkinter calls it on each click
root.mainloop()  # start the event loop: the window stays open and reacts until you close it

# %%
# Use grid layout
import tkinter as tk  # load Tkinter, Python's built-in GUI library, and call it tk
root = tk.Tk()  # create the main window; root is the Python object for it
root.title("AID204")  # text in the window's title bar
# grid arranges widgets in rows and columns; do not mix grid and pack in one parent.
tk.Label(root, text="Name").grid(row=0,column=0)  # grid places widgets in rows and columns: row 0, column 0
tk.Entry(root).grid(row=0,column=1)  # a text box next to it: row 0, column 1
root.mainloop()  # start the event loop: the window stays open and reacts until you close it

