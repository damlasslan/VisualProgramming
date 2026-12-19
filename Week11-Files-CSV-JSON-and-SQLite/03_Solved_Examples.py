# %%
# Decode JSON
# Load a library to use its functions.
import json
# Display the result in the terminal.
print(json.loads('{"value":25}')["value"])

# %%
# Create a database
# Load a library to use its functions.
import sqlite3
# Open a resource and leave its context automatically.
with sqlite3.connect(":memory:") as db:
    # Execute a SQL statement; placeholders bind values safely.
    db.execute("CREATE TABLE readings(value REAL)")
    # Execute a SQL statement; placeholders bind values safely.
    db.execute("INSERT INTO readings VALUES (?)",(25,))
    # Display the result in the terminal.
    print(db.execute("SELECT * FROM readings").fetchall())

# %%
# Query with a parameter
# Load a library to use its functions.
import sqlite3
# Open a resource and leave its context automatically.
with sqlite3.connect(":memory:") as db:
    # Execute a SQL statement; placeholders bind values safely.
    db.execute("CREATE TABLE readings(value REAL)")
    # Execute a SQL statement; placeholders bind values safely.
    db.executemany("INSERT INTO readings VALUES (?)",[(22,),(31,)])
    # Display the result in the terminal.
    print(db.execute("SELECT value FROM readings WHERE value > ?",(30,)).fetchall())

