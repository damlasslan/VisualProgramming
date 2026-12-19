# %%
# Radio buttons
import tkinter as tk  # load Tkinter, Python's built-in GUI library, and call it tk
root = tk.Tk()  # create the main window; root is the Python object for it
root.title("AID204")  # text in the window's title bar
unit = tk.StringVar(value="C")  # a Tkinter variable that holds text; starts as "C"
for option in ["C","F"]:  # create one radio button for each option
    tk.Radiobutton(root,text=option,variable=unit,value=option).pack()  # all buttons share the same variable
root.mainloop()  # start the event loop: the window stays open and reacts until you close it

# %%
# Slider
import tkinter as tk  # load Tkinter, Python's built-in GUI library, and call it tk
root = tk.Tk()  # create the main window; root is the Python object for it
root.title("AID204")  # text in the window's title bar
scale = tk.Scale(root,from_=0,to=50,orient="horizontal")  # a slider from 0 to 50 (from_ has an underscore because from is a Python keyword)
scale.pack()  # place the slider in the window
root.mainloop()  # start the event loop: the window stays open and reacts until you close it

# %%
# Dropdown
import tkinter as tk  # load Tkinter, Python's built-in GUI library, and call it tk
root = tk.Tk()  # create the main window; root is the Python object for it
root.title("AID204")  # text in the window's title bar
from tkinter import ttk  # ttk has more modern-looking widgets
choice = ttk.Combobox(root,values=["S1","S2"],state="readonly")  # a drop-down list; readonly means the user can only pick, not type
choice.current(0)  # select the first option
choice.pack()  # place the drop-down in the window
root.mainloop()  # start the event loop: the window stays open and reacts until you close it

