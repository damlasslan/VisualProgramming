# %%
# Predict the output or visible behavior before running: Create a Series
import pandas as pd  # load pandas (data tables) and call it pd
s = pd.Series([22,25,31])  # a Series is one column of data with an index 0, 1, 2
print(s)  # print the index and values

# %%
# Predict the output or visible behavior before running: Create a DataFrame
import pandas as pd  # load pandas (data tables) and call it pd
df = pd.DataFrame({"sensor":["S1","S2"],"value":[22,31]})  # a DataFrame is a table; each dict key becomes a column
print(df)  # print the table

# %%
# Predict the output or visible behavior before running: Select a column
import pandas as pd  # load pandas (data tables) and call it pd
df = pd.DataFrame({"value":[22,31]})  # a one-column table
print(df["value"].mean())  # pick the column, then compute its mean

