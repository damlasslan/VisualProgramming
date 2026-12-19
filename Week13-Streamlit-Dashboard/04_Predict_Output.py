# %%
# Predict the output or visible behavior before running: Display text
# Load a library to use its functions.
import streamlit as st
# Render an element in the browser app.
st.title("Sensor Monitor")

# %%
# Predict the output or visible behavior before running: Read a number
# Load a library to use its functions.
import streamlit as st
value = st.number_input("Temperature",value=25.0)
# Render an element in the browser app.
st.write(value)

# %%
# Predict the output or visible behavior before running: Use a slider
# Load a library to use its functions.
import streamlit as st
limit = st.slider("Limit",20,40,30)
# Render an element in the browser app.
st.write(limit)

