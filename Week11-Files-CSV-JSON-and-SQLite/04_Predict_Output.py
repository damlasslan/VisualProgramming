# %%
# Predict the output or visible behavior before running: Write text
# Import a specific library component.
from pathlib import Path
Path("demo.txt").write_text("25",encoding="utf-8")

# %%
# Predict the output or visible behavior before running: Read text
# Import a specific library component.
from pathlib import Path
p = Path("demo.txt")
p.write_text("25",encoding="utf-8")
# Display the result in the terminal.
print(p.read_text(encoding="utf-8"))

# %%
# Predict the output or visible behavior before running: Write CSV
# Load a library to use its functions.
import csv
# Open a resource and leave its context automatically.
with open("demo.csv","w",newline="") as f:
    csv.writer(f).writerows([["sensor","value"],["S1",25]])

