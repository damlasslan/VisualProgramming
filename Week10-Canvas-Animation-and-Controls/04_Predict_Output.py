# %%
# Predict the output or visible behavior before running: Draw a rectangle
# Load a library to use its functions.
import tkinter as tk
root = tk.Tk()
root.title("AID204")
canvas = tk.Canvas(root,width=300,height=150)
canvas.pack()
canvas.create_rectangle(20,20,100,80,fill="blue")
# Start the event loop; close the window before running another example.
root.mainloop()

# %%
# Predict the output or visible behavior before running: Draw a circle
# Load a library to use its functions.
import tkinter as tk
root = tk.Tk()
root.title("AID204")
canvas = tk.Canvas(root)
canvas.pack()
canvas.create_oval(20,20,80,80,fill="green")
# Start the event loop; close the window before running another example.
root.mainloop()

# %%
# Predict the output or visible behavior before running: Move an object
# Load a library to use its functions.
import tkinter as tk
root = tk.Tk()
root.title("AID204")
canvas = tk.Canvas(root)
canvas.pack()
item = canvas.create_oval(20,20,60,60)
tk.Button(root,text="Move",command=lambda: canvas.move(item,10,0)).pack()
# Start the event loop; close the window before running another example.
root.mainloop()

