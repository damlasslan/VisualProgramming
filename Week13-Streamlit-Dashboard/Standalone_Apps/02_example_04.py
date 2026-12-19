# Display a warning
# Load a library to use its functions.
import streamlit as st
value = st.number_input("Temperature",value=31.0, key="warning_temperature")
# Run the indented block only when the condition is true.
if value > 30:
    # Render an element in the browser app.
    st.warning("High temperature")
