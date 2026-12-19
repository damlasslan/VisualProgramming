# %%
# D1: Filter rows. Fix the undefined operation so the intended result appears.
# Load a library to use its functions.
import pandas as pd
df = pd.DataFrame({"value":[22,31]})
undefined_operation()  # BUG: restore the intended operation

# %%
# D2: Handle missing values. Fix the undefined operation so the intended result appears.
# Load a library to use its functions.
import pandas as pd
df = pd.DataFrame({"value":[22,None,31]})
undefined_operation()  # BUG: restore the intended operation

# %%
# D3: Group records. Fix the undefined operation so the intended result appears.
# Load a library to use its functions.
import pandas as pd
df = pd.DataFrame({"sensor":["S1","S1","S2"],"value":[22,24,31]})
undefined_operation()  # BUG: restore the intended operation

