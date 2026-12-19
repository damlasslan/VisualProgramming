"""Streamlit dashboard: same database and model as desktop."""
import streamlit as st
import pandas as pd
from dataclasses import asdict
from core import Sensor, Store, AnomalyDetector, threshold_alert

st.title('Intelligent Sensor Monitoring')
st.caption('Simulated educational data — not a validated safety system.')
store = Store()
@st.cache_resource
def detector():
    return AnomalyDetector()

normal = st.button('Sample')
unusual = st.button('Inject anomaly')
if normal or unusual:
    store.add(Sensor().read(unusual))
rows = store.history()
if rows:
    latest = rows[-1]
    st.metric('Temperature (C)', latest.temperature)
    st.metric('Humidity (%)', latest.humidity)
    st.write('Threshold alert:', threshold_alert(latest))
    st.write('AI anomaly:', detector().unusual(latest))
    df = pd.DataFrame([asdict(r) for r in rows])
    st.line_chart(df[['temperature', 'humidity']])
    st.dataframe(df)
    st.download_button('Export CSV', df.to_csv(index=False), 'readings.csv', 'text/csv')
else:
    st.info('Press Sample to collect the first reading.')
