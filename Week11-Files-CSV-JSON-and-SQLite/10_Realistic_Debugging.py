# %%
# Diagnose the problem. Explain the cause and fix it.
# Run only this cell; GUI examples require a desktop.
import sqlite3
c = sqlite3.connect(":memory:")
c.execute("SELECT ?", (25))
