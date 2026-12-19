# %%
# D1: Display a warning. Fix the undefined operation so the intended result appears.
# Load a library to use its functions.
import streamlit as st
value = st.number_input("Temperature",value=31.0)
# Run the indented block only when the condition is true.
if value > 30:
    undefined_operation()  # BUG: restore the intended operation

# %%
# D2: Display a metric. Fix the undefined operation so the intended result appears.
# Load a library to use its functions.
import streamlit as st
undefined_operation()  # BUG: restore the intended operation

# %%
# D3: Display a table. Fix the undefined operation so the intended result appears.
# Load a library to use its functions.
import streamlit as st
# Load a library to use its functions.
import pandas as pd
undefined_operation()  # BUG: restore the intended operation

