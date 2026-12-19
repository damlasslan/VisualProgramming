# %%
# Predict the output or visible behavior before running: Create a Series
# Load a library to use its functions.
import pandas as pd
s = pd.Series([22,25,31])
# Display the result in the terminal.
print(s)

# %%
# Predict the output or visible behavior before running: Create a DataFrame
# Load a library to use its functions.
import pandas as pd
df = pd.DataFrame({"sensor":["S1","S2"],"value":[22,31]})
# Display the result in the terminal.
print(df)

# %%
# Predict the output or visible behavior before running: Select a column
# Load a library to use its functions.
import pandas as pd
df = pd.DataFrame({"value":[22,31]})
# Display the result in the terminal.
print(df["value"].mean())

