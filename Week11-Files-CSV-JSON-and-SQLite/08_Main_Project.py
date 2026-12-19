# %%
# Sensor monitoring project: Files CSV JSON and SQLite
# Load a library to use its functions.
import sqlite3, csv
# Open a resource and leave its context automatically.
with sqlite3.connect("monitor.db") as db:
    # Execute a SQL statement; placeholders bind values safely.
    db.execute("CREATE TABLE IF NOT EXISTS readings(value REAL)")
    # Execute a SQL statement; placeholders bind values safely.
    db.executemany("INSERT INTO readings VALUES (?)",[(22,),(25,),(31,)])
    rows = db.execute("SELECT value FROM readings").fetchall()
# Open a resource and leave its context automatically.
with open("readings.csv","w",newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["value"])
    writer.writerows(rows)
# Display the result in the terminal.
print("Saved",len(rows),"readings")

