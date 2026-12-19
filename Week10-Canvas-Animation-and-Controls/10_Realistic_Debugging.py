# %%
# Diagnose the problem. Explain the cause and fix it.
# Run only this cell; GUI examples require a desktop.
import tkinter as tk
root = tk.Tk()
c = tk.Canvas(root)
c.pack()
c.create_rectangle(10, 10, 80)
root.mainloop()
