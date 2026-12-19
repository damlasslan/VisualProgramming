# %%
# Sensor monitoring project: Desktop GUI
# Load a library to use its functions.
import tkinter as tk
root = tk.Tk()
root.title("AID204")
entry = tk.Entry(root)
entry.pack()
status = tk.Label(root,text="Ready")
status.pack()
# Define a reusable function; the indented lines form its body.
def check():
    # Attempt an operation that may fail.
    try:
        value = float(entry.get())
        status.config(text="Warning" if value > 30 else "Normal")
    # Handle the specified exception.
    except ValueError:
        status.config(text="Invalid reading")
tk.Button(root,text="Check temperature",command=check).pack()
# Start the event loop; close the window before running another example.
root.mainloop()

