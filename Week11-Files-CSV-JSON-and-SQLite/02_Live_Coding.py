# %%
# Write text
# Import a specific library component.
from pathlib import Path
# Path represents a file location; write_text creates or replaces the file.
Path("demo.txt").write_text("25",encoding="utf-8")

# %%
# Read text
# Import a specific library component.
from pathlib import Path
p = Path("demo.txt")
p.write_text("25",encoding="utf-8")
# Display the result in the terminal.
print(p.read_text(encoding="utf-8"))

# %%
# Write CSV
# Load a library to use its functions.
import csv
# Open a resource and leave its context automatically.
# w opens for writing; with closes the file automatically.
with open("demo.csv","w",newline="") as f:
    csv.writer(f).writerows([["sensor","value"],["S1",25]])

# %%
# Read CSV
# Load a library to use its functions.
import csv, io
f = io.StringIO("sensor,value\nS1,25\n")
# Repeat the indented block for each item.
for row in csv.DictReader(f):
    # Display the result in the terminal.
    print(row["sensor"],float(row["value"]))

# %%
# Encode JSON
# Load a library to use its functions.
import json
# Display the result in the terminal.
# dumps converts a Python dictionary to JSON text.
print(json.dumps({"sensor":"S1","value":25}))


# %%
# SQLite stores tables in a database. :memory: creates a temporary database.
import sqlite3
connection = sqlite3.connect(":memory:")
# CREATE TABLE defines a table; REAL is a numeric SQL column type.
connection.execute("CREATE TABLE readings (value REAL)")
# ? is a placeholder: pass values separately rather than building SQL text.
connection.execute("INSERT INTO readings VALUES (?)", (25,))
print(connection.execute("SELECT value FROM readings").fetchall())
connection.close()
