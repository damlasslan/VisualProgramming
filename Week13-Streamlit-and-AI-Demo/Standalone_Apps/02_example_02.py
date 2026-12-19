# Read a number
import streamlit as st  # load Streamlit and call it st for short
# number_input returns the current numeric widget value.
value = st.number_input("Temperature",value=25.0)  # number box; returns the number currently in it
st.write(value)  # show the value on the page
