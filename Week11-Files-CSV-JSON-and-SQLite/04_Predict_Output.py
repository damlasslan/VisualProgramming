# %%
# Predict the output or visible behavior before running: Write text
from pathlib import Path  # Path represents a file path and has helper methods
Path("demo.txt").write_text("25",encoding="utf-8")  # create demo.txt (or overwrite it) with the text 25

# %%
# Predict the output or visible behavior before running: Read text
from pathlib import Path  # Path represents a file path and has helper methods
p = Path("demo.txt")  # a Path object for the file demo.txt in this folder
p.write_text("25",encoding="utf-8")  # write the text 25 into the file
print(p.read_text(encoding="utf-8"))  # read the whole file back as text

# %%
# Predict the output or visible behavior before running: Write CSV
import csv  # load the module for CSV (comma-separated values) files
# Open a resource and leave its context automatically.
with open("demo.csv","w",newline="") as f:  # open the file for writing (w); with closes it automatically at the end
    csv.writer(f).writerows([["sensor","value"],["S1",25]])  # write a header row and one data row

