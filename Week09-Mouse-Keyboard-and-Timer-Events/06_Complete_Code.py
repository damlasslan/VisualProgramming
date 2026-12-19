# %%
# C1: Delayed action. Complete the missing operation.
import tkinter as tk  # load Tkinter, Python's built-in GUI library, and call it tk
root = tk.Tk()  # create the main window; root is the Python object for it
root.title("AID204")  # text in the window's title bar
label = tk.Label(root,text="Wait")  # a label that changes after a delay
label.pack()  # place the label in the window
raise RuntimeError("TODO: replace this line with the correct operation")  # placeholder: replace this line with your code
root.mainloop()  # start the event loop: the window stays open and reacts until you close it

# %%
# C2: Repeating timer. Complete the missing operation.
import tkinter as tk  # load Tkinter, Python's built-in GUI library, and call it tk
root = tk.Tk()  # create the main window; root is the Python object for it
root.title("AID204")  # text in the window's title bar
count = 0  # the counter shown in the label
label = tk.Label(root)  # an empty label for showing results
label.pack()  # place the label in the window
def tick():  # the function that runs on every timer step
    global count  # we change the count variable defined outside the function
    count += 1  # add one to the counter
    label.config(text=count)  # show the new count
    # Schedule a callback without blocking the interface.
    root.after(1000,tick)  # schedule the next tick in 1000 ms: this makes a repeating timer
raise RuntimeError("TODO: replace this line with the correct operation")  # placeholder: replace this line with your code
root.mainloop()  # start the event loop: the window stays open and reacts until you close it

# %%
# C3: Cancel a timer. Complete the missing operation.
import tkinter as tk  # load Tkinter, Python's built-in GUI library, and call it tk
root = tk.Tk()  # create the main window; root is the Python object for it
root.title("AID204")  # text in the window's title bar
label = tk.Label(root,text="Waiting")  # a label that will change after 5 seconds
label.pack()  # place the label in the window
job = root.after(5000,lambda: label.config(text="Done"))  # after() returns an id that we can use to cancel the timer
raise RuntimeError("TODO: replace this line with the correct operation")  # placeholder: replace this line with your code
root.mainloop()  # start the event loop: the window stays open and reacts until you close it

