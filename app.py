import streamlit as st
import numpy as np
import pickle

# Load model
with open("rf_model.pkl", "rb") as f:
    model = pickle.load(f)

#Page config
st.set_page_config(page_title="AQI Prediction", layout="centered")

#Title
st.markdown("<h1 style='text-align: center; color: #2E86C1;'>Air Quality Index (AQI) Prediction</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: gray;'>Enter pollutant concentrations & weather conditions below</p>", unsafe_allow_html=True)
st.write("---")

#Layout with two columns
col1, col2 = st.columns(2)

with col1:
    pm25 = st.number_input("PM2.5 (µg/m³)", min_value=0.0, max_value=500.0, value=25.0)
    pm10 = st.number_input("PM10 (µg/m³)", min_value=0.0, max_value=600.0, value=50.0)
    ozone = st.number_input("Ozone (µg/m³)", min_value=0.0, max_value=300.0, value=15.0)
    no2 = st.number_input("NO2 (µg/m³)", min_value=0.0, max_value=400.0, value=20.0)

with col2:
    co = st.number_input("CO (mg/m³)", min_value=0.0, max_value=50.0, value=1.0)
    so2 = st.number_input("SO2 (µg/m³)", min_value=0.0, max_value=300.0, value=10.0)
    temperature_f = st.number_input("Temperature (°C)", min_value=-25.0, max_value=60.0, value=25.0)
    humidity = st.number_input("Humidity (%)", min_value=0.0, max_value=100.0, value=40.0)

st.write("---")

#Prediction Button
if st.button("🔮 Predict AQI", use_container_width=True):
    input_data = np.array([[pm25, pm10, ozone, no2, co, so2, temperature_f, humidity]])
    prediction = model.predict(input_data)[0]

    st.markdown(
        f"""
        <div style="background-color:#EAF2F8; padding:20px; border-radius:15px; text-align:center; box-shadow: 2px 2px 10px rgba(0,0,0,0.1);">
            <h2 style="color:#1F618D;">🌟 Predicted AQI</h2>
            <p style="font-size:28px; font-weight:bold; color:#2E4053;">{prediction:.2f}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

