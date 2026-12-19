# %%
# Read and display input
import tkinter as tk  # load Tkinter, Python's built-in GUI library, and call it tk
root = tk.Tk()  # create the main window; root is the Python object for it
root.title("AID204")  # text in the window's title bar
entry = tk.Entry(root)  # a one-line text box
entry.pack()  # place the text box in the window
label = tk.Label(root)  # an empty label for showing results
label.pack()  # place the label in the window
tk.Button(root,text="Show",command=lambda: label.config(text=entry.get())).pack()  # lambda is a small unnamed function: copy the box text into the label
root.mainloop()  # start the event loop: the window stays open and reacts until you close it

# %%
# Use a frame
import tkinter as tk  # load Tkinter, Python's built-in GUI library, and call it tk
root = tk.Tk()  # create the main window; root is the Python object for it
root.title("AID204")  # text in the window's title bar
frame = tk.Frame(root)  # a Frame is an invisible container that groups widgets
frame.pack()  # place the frame in the window
tk.Label(frame,text="Sensor").pack()  # this label goes inside the frame, not directly in root
root.mainloop()  # start the event loop: the window stays open and reacts until you close it

# %%
# Validate input
import tkinter as tk  # load Tkinter, Python's built-in GUI library, and call it tk
root = tk.Tk()  # create the main window; root is the Python object for it
root.title("AID204")  # text in the window's title bar
entry = tk.Entry(root)  # a one-line text box
entry.pack()  # place the text box in the window
label = tk.Label(root)  # an empty label for showing results
label.pack()  # place the label in the window
def check():  # the function the button will call
    try:  # try to convert the text ...
        label.config(text=float(entry.get()))  # read the box and convert the text to a number
    except ValueError:  # ... if the text is not a number, run this instead
        label.config(text="Invalid")  # show an error message in the label
tk.Button(root,text="Check",command=check).pack()  # a button that runs check on each click
root.mainloop()  # start the event loop: the window stays open and reacts until you close it

