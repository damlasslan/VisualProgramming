# %%
# Diagnose the problem. Explain the cause and fix it.
# Run only this cell; GUI examples require a desktop.
import tkinter as tk
root = tk.Tk()
def tick():
    print("Tick")
root.after(1000, tick())
root.mainloop()
