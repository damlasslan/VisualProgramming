# %%
# Radio buttons
# Load a library to use its functions.
import tkinter as tk
root = tk.Tk()
root.title("AID204")
unit = tk.StringVar(value="C")
# Repeat the indented block for each item.
for option in ["C","F"]:
    tk.Radiobutton(root,text=option,variable=unit,value=option).pack()
# Start the event loop; close the window before running another example.
root.mainloop()

# %%
# Slider
# Load a library to use its functions.
import tkinter as tk
root = tk.Tk()
root.title("AID204")
scale = tk.Scale(root,from_=0,to=50,orient="horizontal")
scale.pack()
# Start the event loop; close the window before running another example.
root.mainloop()

# %%
# Dropdown
# Load a library to use its functions.
import tkinter as tk
root = tk.Tk()
root.title("AID204")
# Import a specific library component.
from tkinter import ttk
choice = ttk.Combobox(root,values=["S1","S2"],state="readonly")
choice.current(0)
choice.pack()
# Start the event loop; close the window before running another example.
root.mainloop()

