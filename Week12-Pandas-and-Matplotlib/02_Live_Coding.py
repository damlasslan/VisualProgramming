# %%
# Create a Series
import pandas as pd  # load pandas (data tables) and call it pd
# A Series is a one-dimensional labeled collection.
s = pd.Series([22,25,31])  # a Series is one column of data with an index 0, 1, 2
print(s)  # print the index and values

# %%
# Create a DataFrame
import pandas as pd  # load pandas (data tables) and call it pd
# A DataFrame is a table with named columns and indexed rows.
df = pd.DataFrame({"sensor":["S1","S2"],"value":[22,31]})  # a DataFrame is a table; each dict key becomes a column
print(df)  # print the table

# %%
# Select a column
import pandas as pd  # load pandas (data tables) and call it pd
df = pd.DataFrame({"value":[22,31]})  # a one-column table
print(df["value"].mean())  # pick the column, then compute its mean

# %%
# Filter rows
import pandas as pd  # load pandas (data tables) and call it pd
df = pd.DataFrame({"value":[22,31]})  # a one-column table
# The comparison creates a Boolean mask; indexing selects matching rows.
print(df[df["value"]>30])  # keep only the rows where value is above 30

# %%
# Handle missing values
import pandas as pd  # load pandas (data tables) and call it pd
df = pd.DataFrame({"value":[22,None,31]})  # None becomes a missing value (NaN)
# None represents missing data here; dropna removes rows with missing values.
print(df.dropna())  # dropna removes rows with missing values


# %%
# pyplot creates charts. plot draws a line; show displays the figure.
import matplotlib.pyplot as plt  # load the plotting module and call it plt
plt.plot([1, 2, 3], [22, 25, 31])  # draw a line: x values first, then y values
plt.xlabel("Reading number")  # label the x axis
plt.ylabel("Temperature (C)")  # label the y axis
plt.show()  # open the chart window (close it to continue)
