# Use session state
import streamlit as st  # load Streamlit and call it st for short
if "count" not in st.session_state:  # first run: the counter does not exist yet
    st.session_state.count = 0  # create the counter; session_state keeps it between reruns
if st.button("Add"):  # True only in the run right after a click
    st.session_state.count += 1  # add one to the stored counter
st.write(st.session_state.count)  # show the counter
