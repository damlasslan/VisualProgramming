# %%
# Display a table
# Load a library to use its functions.
import streamlit as st
# Load a library to use its functions.
import pandas as pd
# Render an element in the browser app.
st.dataframe(pd.DataFrame({"value":[22,25,31]}))

# %%
# Display a chart
# Load a library to use its functions.
import streamlit as st
# Render an element in the browser app.
st.line_chart([22,25,31])

# %%
# Use session state
# Load a library to use its functions.
import streamlit as st
# Run the indented block only when the condition is true.
if "count" not in st.session_state:
    # Render an element in the browser app.
    st.session_state.count = 0
# Run the indented block only when the condition is true.
if st.button("Add"):
    # Render an element in the browser app.
    st.session_state.count += 1
# Render an element in the browser app.
st.write(st.session_state.count)

