# %%
# Sensor monitoring project: Files CSV JSON and SQLite
import sqlite3, csv  # load the database and CSV modules
# Open a resource and leave its context automatically.
with sqlite3.connect("monitor.db") as db:  # open (or create) the file monitor.db in this folder
    # Execute a SQL statement; placeholders bind values safely.
    db.execute("CREATE TABLE IF NOT EXISTS readings(value REAL)")  # create the table only on the first run
    # Execute a SQL statement; placeholders bind values safely.
    db.executemany("INSERT INTO readings VALUES (?)",[(22,),(25,),(31,)])  # insert three readings
    rows = db.execute("SELECT value FROM readings").fetchall()  # read every stored reading
# Open a resource and leave its context automatically.
with open("readings.csv","w",newline="") as f:  # open a CSV file for writing
    writer = csv.writer(f)  # a writer object that writes rows into f
    writer.writerow(["value"])  # the header row
    writer.writerows(rows)  # all data rows
print("Saved",len(rows),"readings")  # tell the user how many rows were saved

