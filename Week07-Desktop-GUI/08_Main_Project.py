# %%
# Sensor monitoring project: Desktop GUI
import tkinter as tk  # load Tkinter, Python's built-in GUI library, and call it tk
root = tk.Tk()  # create the main window; root is the Python object for it
root.title("AID204")  # text in the window's title bar
entry = tk.Entry(root)  # a one-line text box
entry.pack()  # place the text box in the window
status = tk.Label(root,text="Ready")  # a label that shows the result
status.pack()  # place it in the window
def check():  # the function the button will call
    try:  # try to convert the text ...
        value = float(entry.get())  # read the box and convert the text to a number
        status.config(text="Warning" if value > 30 else "Normal")  # show Warning above 30, otherwise Normal
    except ValueError:  # ... if the text is not a number, run this instead
        status.config(text="Invalid reading")  # shown when the text was not a number
tk.Button(root,text="Check temperature",command=check).pack()  # a button that runs check on each click
root.mainloop()  # start the event loop: the window stays open and reacts until you close it

