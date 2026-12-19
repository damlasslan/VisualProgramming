# %%
# Decode JSON
import json  # load the module for JSON text
print(json.loads('{"value":25}')["value"])  # loads turns JSON text into a dict; then read the key

# %%
# Create a database
import sqlite3  # load Python's built-in SQLite database module
# Open a resource and leave its context automatically.
with sqlite3.connect(":memory:") as db:  # open a temporary database; with saves the changes at the end
    # Execute a SQL statement; placeholders bind values safely.
    db.execute("CREATE TABLE readings(value REAL)")  # create a table with one number column
    # Execute a SQL statement; placeholders bind values safely.
    db.execute("INSERT INTO readings VALUES (?)",(25,))  # insert one row; the ? is filled from the tuple
    print(db.execute("SELECT * FROM readings").fetchall())  # * means all columns

# %%
# Query with a parameter
import sqlite3  # load Python's built-in SQLite database module
# Open a resource and leave its context automatically.
with sqlite3.connect(":memory:") as db:  # open a temporary database; with saves the changes at the end
    # Execute a SQL statement; placeholders bind values safely.
    db.execute("CREATE TABLE readings(value REAL)")  # create a table with one number column
    # Execute a SQL statement; placeholders bind values safely.
    db.executemany("INSERT INTO readings VALUES (?)",[(22,),(31,)])  # insert several rows at once, one tuple per row
    print(db.execute("SELECT value FROM readings WHERE value > ?",(30,)).fetchall())  # WHERE keeps only rows above 30

