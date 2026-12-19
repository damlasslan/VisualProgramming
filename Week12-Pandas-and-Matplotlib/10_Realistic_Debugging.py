# %%
# Diagnose the problem. Explain the cause and fix it.
# Run only this cell; GUI examples require a desktop.
import pandas as pd  # load pandas (data tables) and call it pd
df = pd.DataFrame({"temperature": [20, 30]})  # a table with one temperature column
print(df["Temperature"].mean())  # print the mean temperature
