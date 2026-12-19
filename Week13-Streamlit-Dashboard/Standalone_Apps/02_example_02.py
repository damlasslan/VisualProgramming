# Read a number
# Load a library to use its functions.
import streamlit as st
# number_input returns the current numeric widget value.
value = st.number_input("Temperature",value=25.0)
# Render an element in the browser app.
st.write(value)
