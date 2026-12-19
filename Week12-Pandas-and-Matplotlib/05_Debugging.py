# %%
# D1: Filter rows. Fix the undefined operation so the intended result appears.
import pandas as pd  # load pandas (data tables) and call it pd
df = pd.DataFrame({"value":[22,31]})  # a one-column table
undefined_operation()  # BUG: restore the intended operation

# %%
# D2: Handle missing values. Fix the undefined operation so the intended result appears.
import pandas as pd  # load pandas (data tables) and call it pd
df = pd.DataFrame({"value":[22,None,31]})  # None becomes a missing value (NaN)
undefined_operation()  # BUG: restore the intended operation

# %%
# D3: Group records. Fix the undefined operation so the intended result appears.
import pandas as pd  # load pandas (data tables) and call it pd
df = pd.DataFrame({"sensor":["S1","S1","S2"],"value":[22,24,31]})  # a table with two readings from S1 and one from S2
undefined_operation()  # BUG: restore the intended operation

