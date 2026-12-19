# %%
# Predict the output or visible behavior before running: Create a window
import tkinter as tk  # load Tkinter, Python's built-in GUI library, and call it tk
root = tk.Tk()  # create the main window; root is the Python object for it
root.title("AID204")  # text in the window's title bar
root.geometry("300x180")  # window size: 300 pixels wide, 180 high
root.mainloop()  # start the event loop: the window stays open and reacts until you close it

# %%
# Predict the output or visible behavior before running: Show a label
import tkinter as tk  # load Tkinter, Python's built-in GUI library, and call it tk
root = tk.Tk()  # create the main window; root is the Python object for it
root.title("AID204")  # text in the window's title bar
tk.Label(root, text="Hello").pack()  # create a text label inside root; pack() places it in the window
root.mainloop()  # start the event loop: the window stays open and reacts until you close it

# %%
# Predict the output or visible behavior before running: Read an entry
import tkinter as tk  # load Tkinter, Python's built-in GUI library, and call it tk
root = tk.Tk()  # create the main window; root is the Python object for it
root.title("AID204")  # text in the window's title bar
entry = tk.Entry(root)  # a one-line text box
entry.pack()  # place the text box in the window
root.mainloop()  # start the event loop: the window stays open and reacts until you close it

