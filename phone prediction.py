import streamlit as st
import numpy as np
import joblib

# Load the trained model
model = joblib.load('used_device_data.csv')  # update path as needed

st.title("📱 Used Phones & Tablets Price Estimator")

# Input fields
brand = st.selectbox("Brand", ["Apple", "Samsung", "OnePlus", "Xiaomi", "Other"])
model_name = st.text_input("Model Name", "e.g. iPhone 12")
storage = st.number_input("Storage (GB)", min_value=8, max_value=1024, step=8)
age = st.number_input("Age (years)", min_value=0.0, format="%.1f")
condition = st.selectbox("Condition", ["Excellent", "Good", "Fair", "Poor"])
original_price = st.number_input("Original Price (₹)", min_value=1000.0, format="%.2f")
battery_health = st.number_input("Battery Health (%)", min_value=50, max_value=100, step=1)

warranty = st.selectbox("Warranty Available?", ["No", "Yes"])
accessories = st.selectbox("Accessories Included?", ["No", "Yes"])

# Encoding categorical inputs
brand_dict = {"Apple": 0, "Samsung": 1, "OnePlus": 2, "Xiaomi": 3, "Other": 4}
condition_dict = {"Excellent": 3, "Good": 2, "Fair": 1, "Poor": 0}
yes_no_dict = {"No": 0, "Yes": 1}

brand_encoded = brand_dict[brand]
condition_encoded = condition_dict[condition]
warranty_encoded = yes_no_dict[warranty]
accessories_encoded = yes_no_dict[accessories]

# Predict button
if st.button("Estimate Price"):
    input_features = np.array([[
        brand_encoded,
        storage,
        age,
        condition_encoded,
        original_price,
        battery_health,
        warranty_encoded,
        accessories_encoded
    ]])

    predicted_price = model.predict(input_features)[0]

    st.success(f"💰 Estimated Resale Price: ₹{predicted_price:,.2f}")
