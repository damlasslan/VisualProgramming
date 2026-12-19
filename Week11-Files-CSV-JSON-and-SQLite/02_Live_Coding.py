# %%
# Write text
from pathlib import Path  # Path represents a file path and has helper methods
# Path represents a file location; write_text creates or replaces the file.
Path("demo.txt").write_text("25",encoding="utf-8")  # create demo.txt (or overwrite it) with the text 25

# %%
# Read text
from pathlib import Path  # Path represents a file path and has helper methods
p = Path("demo.txt")  # a Path object for the file demo.txt in this folder
p.write_text("25",encoding="utf-8")  # write the text 25 into the file
print(p.read_text(encoding="utf-8"))  # read the whole file back as text

# %%
# Write CSV
import csv  # load the module for CSV (comma-separated values) files
# Open a resource and leave its context automatically.
# w opens for writing; with closes the file automatically.
with open("demo.csv","w",newline="") as f:  # open the file for writing (w); with closes it automatically at the end
    csv.writer(f).writerows([["sensor","value"],["S1",25]])  # write a header row and one data row

# %%
# Read CSV
import csv, io  # load csv and io (io lets a string act like a file)
f = io.StringIO("sensor,value\nS1,25\n")  # a fake file in memory with two lines
for row in csv.DictReader(f):  # DictReader turns each line into a dict using the header row as keys
    print(row["sensor"],float(row["value"]))  # CSV values are text, so convert value to a number

# %%
# Encode JSON
import json  # load the module for JSON text
# dumps converts a Python dictionary to JSON text.
print(json.dumps({"sensor":"S1","value":25}))  # dumps turns a Python dict into JSON text


# %%
# SQLite stores tables in a database. :memory: creates a temporary database.
import sqlite3  # load Python's built-in SQLite database module
connection = sqlite3.connect(":memory:")  # open a temporary database that lives only in memory
# CREATE TABLE defines a table; REAL is a numeric SQL column type.
connection.execute("CREATE TABLE readings (value REAL)")  # create a table with one column of decimal numbers
# ? is a placeholder: pass values separately rather than building SQL text.
connection.execute("INSERT INTO readings VALUES (?)", (25,))  # ? is a placeholder; the value comes from the tuple (25,)
print(connection.execute("SELECT value FROM readings").fetchall())  # read all rows as a list of tuples
connection.close()  # close the database connection
