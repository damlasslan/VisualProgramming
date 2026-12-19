# %%
# Diagnose the problem. Explain the cause and fix it.
# Run only this cell; GUI examples require a desktop.
import tkinter as tk
root = tk.Tk()
def greet():
    print("Hello")
tk.Button(root, text="Click", command=greet()).pack()
root.mainloop()
