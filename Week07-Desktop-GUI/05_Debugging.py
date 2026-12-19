# %%
# D1: Handle a button. Fix the undefined operation so the intended result appears.
import tkinter as tk  # load Tkinter, Python's built-in GUI library, and call it tk
root = tk.Tk()  # create the main window; root is the Python object for it
root.title("AID204")  # text in the window's title bar
def clicked():  # the function the button will call
    label.config(text="Clicked")  # config changes a widget option after it was created
label = tk.Label(root, text="Ready")  # a label we keep in a variable so we can change it later
label.pack()  # place the label in the window
undefined_operation()  # BUG: restore the intended operation
root.mainloop()  # start the event loop: the window stays open and reacts until you close it

# %%
# D2: Use grid layout. Fix the undefined operation so the intended result appears.
import tkinter as tk  # load Tkinter, Python's built-in GUI library, and call it tk
root = tk.Tk()  # create the main window; root is the Python object for it
root.title("AID204")  # text in the window's title bar
tk.Label(root, text="Name").grid(row=0,column=0)  # grid places widgets in rows and columns: row 0, column 0
undefined_operation()  # BUG: restore the intended operation
root.mainloop()  # start the event loop: the window stays open and reacts until you close it

# %%
# D3: Read and display input. Fix the undefined operation so the intended result appears.
import tkinter as tk  # load Tkinter, Python's built-in GUI library, and call it tk
root = tk.Tk()  # create the main window; root is the Python object for it
root.title("AID204")  # text in the window's title bar
entry = tk.Entry(root)  # a one-line text box
entry.pack()  # place the text box in the window
label = tk.Label(root)  # an empty label for showing results
label.pack()  # place the label in the window
undefined_operation()  # BUG: restore the intended operation
root.mainloop()  # start the event loop: the window stays open and reacts until you close it

