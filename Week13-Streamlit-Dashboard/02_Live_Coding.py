# %%
# Display text
# Load a library to use its functions.
import streamlit as st
# Render an element in the browser app.
# Streamlit runs the script from top to bottom again on widget interaction.
st.title("Sensor Monitor")

# %%
# Read a number
# Load a library to use its functions.
import streamlit as st
# number_input returns the current numeric widget value.
value = st.number_input("Temperature",value=25.0)
# Render an element in the browser app.
st.write(value)

# %%
# Use a slider
# Load a library to use its functions.
import streamlit as st
limit = st.slider("Limit",20,40,30)
# Render an element in the browser app.
st.write(limit)

# %%
# Display a warning
# Load a library to use its functions.
import streamlit as st
value = st.number_input("Temperature",value=31.0, key="warning_temperature")
# Run the indented block only when the condition is true.
if value > 30:
    # Render an element in the browser app.
    st.warning("High temperature")

# %%
# Display a metric
# Load a library to use its functions.
import streamlit as st
# Render an element in the browser app.
st.metric("Temperature","25 C")

