import streamlit as st
import numpy as np
import joblib

# Load trained model
model = joblib.load('energy_model.joblib')

st.title("⚡Tamilnadu Energy Consumption Predictor")
st.write("Estimate energy usage based on building and environmental features.")

# Input fields
building_type = st.selectbox("Building Type", ["Residential", "Commercial", "Industrial"])
square_footage = st.number_input("Square Footage", min_value=100.0, step=50.0)
occupants = st.number_input("Number of Occupants", min_value=1, step=1)
appliances = st.number_input("Number of Appliances Used", min_value=1, step=1)
temperature = st.number_input("Average Temperature (°C)", min_value=-10.0, max_value=50.0, step=0.5)
day_of_week = st.selectbox("Day of Week", ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"])

# Encode categorical features (must match training)
building_map = {"Residential": 0, "Commercial": 1, "Industrial": 2}
day_map = {"Monday": 0, "Tuesday": 1, "Wednesday": 2, "Thursday": 3,
           "Friday": 4, "Saturday": 5, "Sunday": 6}

building_encoded = building_map[building_type]
day_encoded = day_map[day_of_week]

# Predict
if st.button("Predict Energy Consumption"):
    input_data = np.array([[building_encoded, square_footage, occupants,
                            appliances, temperature, day_encoded]])
    prediction = model.predict(input_data)[0]

    st.success(f"⚡ Estimated Energy Consumption: {prediction:,.2f} units")
