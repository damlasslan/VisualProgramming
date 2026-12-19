# %%
# C1: Display a warning. Complete the missing operation.
import streamlit as st  # load Streamlit and call it st for short
value = st.number_input("Temperature", value=31.0)  # number box with a starting value
if value > 30:  # check whether the temperature is above 30
    raise RuntimeError("TODO: replace this line with the correct operation")  # placeholder: write your line here

# %%
# C2: Display a metric. Complete the missing operation.
import streamlit as st  # load Streamlit and call it st for short
raise RuntimeError("TODO: replace this line with the correct operation")  # placeholder: write your line here

# %%
# C3: Display a table. Complete the missing operation.
import streamlit as st  # load Streamlit and call it st for short
import pandas as pd  # load pandas and call it pd for short
raise RuntimeError("TODO: replace this line with the correct operation")  # placeholder: write your line here

# %%
# C4: Use a held-out example. Complete the missing operation.
from sklearn.ensemble import IsolationForest  # load the model class
train = [[20], [21], [22], [23], [24], [25]]  # readings used for learning
test = [[23], [60]]  # new readings the model has not seen
model = IsolationForest(random_state=42).fit(train)  # learn only from the training readings
raise RuntimeError("TODO: replace this line with the correct operation")  # placeholder: write your line here
