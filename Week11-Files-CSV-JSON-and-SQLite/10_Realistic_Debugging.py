# %%
# Diagnose the problem. Explain the cause and fix it.
# Run only this cell; GUI examples require a desktop.
import sqlite3  # load Python's built-in SQLite database module
c = sqlite3.connect(":memory:")  # open a temporary database
c.execute("SELECT ?", (25))  # run a query with one placeholder value
