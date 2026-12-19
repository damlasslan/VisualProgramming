# %%
# Create a Series
# Load a library to use its functions.
import pandas as pd
# A Series is a one-dimensional labeled collection.
s = pd.Series([22,25,31])
# Display the result in the terminal.
print(s)

# %%
# Create a DataFrame
# Load a library to use its functions.
import pandas as pd
# A DataFrame is a table with named columns and indexed rows.
df = pd.DataFrame({"sensor":["S1","S2"],"value":[22,31]})
# Display the result in the terminal.
print(df)

# %%
# Select a column
# Load a library to use its functions.
import pandas as pd
df = pd.DataFrame({"value":[22,31]})
# Display the result in the terminal.
print(df["value"].mean())

# %%
# Filter rows
# Load a library to use its functions.
import pandas as pd
df = pd.DataFrame({"value":[22,31]})
# Display the result in the terminal.
# The comparison creates a Boolean mask; indexing selects matching rows.
print(df[df["value"]>30])

# %%
# Handle missing values
# Load a library to use its functions.
import pandas as pd
df = pd.DataFrame({"value":[22,None,31]})
# Display the result in the terminal.
# None represents missing data here; dropna removes rows with missing values.
print(df.dropna())


# %%
# pyplot creates charts. plot draws a line; show displays the figure.
import matplotlib.pyplot as plt
plt.plot([1, 2, 3], [22, 25, 31])
plt.xlabel("Reading number")
plt.ylabel("Temperature (C)")
plt.show()
