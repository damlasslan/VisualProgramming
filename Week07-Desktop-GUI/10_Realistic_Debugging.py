# %%
# Diagnose the problem. Explain the cause and fix it.
# Run only this cell; GUI examples require a desktop.
import tkinter as tk  # load Tkinter, Python's built-in GUI library, and call it tk
root = tk.Tk()  # create the main window; root is the Python object for it
def greet():  # the function the button should call
    print("Hello")  # print a greeting in the terminal
tk.Button(root, text="Click", command=greet()).pack()  # a button connected to greet
root.mainloop()  # start the event loop: the window stays open and reacts until you close it
