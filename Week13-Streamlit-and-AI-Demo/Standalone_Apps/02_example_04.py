# Display a warning
import streamlit as st  # load Streamlit and call it st for short
value = st.number_input("Temperature",value=31.0, key="warning_temperature")  # key gives this widget a unique name
if value > 30:  # check whether the temperature is above 30
    st.warning("High temperature")  # show a yellow warning box only when the check is true
