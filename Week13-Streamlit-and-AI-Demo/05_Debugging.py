# %%
# D1: Display a warning. Fix the undefined operation so the intended result appears.
import streamlit as st  # load Streamlit and call it st for short
value = st.number_input("Temperature", value=31.0)  # number box with a starting value
if value > 30:  # check whether the temperature is above 30
    undefined_operation()  # BUG: restore the intended operation

# %%
# D2: Display a metric. Fix the undefined operation so the intended result appears.
import streamlit as st  # load Streamlit and call it st for short
undefined_operation()  # BUG: restore the intended operation

# %%
# D3: Display a table. Fix the undefined operation so the intended result appears.
import streamlit as st  # load Streamlit and call it st for short
import pandas as pd  # load pandas and call it pd for short
undefined_operation()  # BUG: restore the intended operation

# %%
# D4: Interpret predictions. Fix the undefined operation so the intended result appears.
from sklearn.ensemble import IsolationForest  # load the model class
model = IsolationForest(random_state=42).fit([[20], [21], [22], [23], [24], [25]])  # train on normal readings
for label in model.predict([[22], [50]]):  # go through each answer the model gives
    undefined_operation()  # BUG: restore the intended operation
