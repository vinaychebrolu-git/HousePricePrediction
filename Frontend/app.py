import streamlit as st
import requests
import json

st.title("House Price Prediction")

col1, col2 = st.columns(2)
with col1:
    name = st.text_input("Name")
with col2:
    email = st.text_input("Email")

bedrooms = st.number_input("Bedrooms (0 - 5)", min_value=0, max_value=5, value=3)
bathrooms = st.number_input("Bathrooms (0 - 5)", min_value=0, max_value=5, value=2)
sqft_living = st.number_input("Square Feet Living (0 - 10000)", min_value=0, max_value=10000, value=1500)
sqft_lot = st.number_input("Square Feet Lot (0 - 100000)", min_value=0, max_value=100000, value=5000)
floors = st.number_input("Floors (0 - 10)", min_value=0, max_value=10, value=1)
waterfront = st.selectbox("Waterfront (0, 1)", options=[0, 1], index=0)
view = st.selectbox("View (0 - 4)", options=[0, 1, 2, 3, 4], index=0)
condition = st.selectbox("Condition (0 - 4)", options=[1, 2, 3, 4, 5], index=2)
yr_built = st.number_input("Year Built (1900 - 2023)", min_value=1900, max_value=2023, value=2000)
yr_renovated = st.number_input("Year Renovated (1900 - 2023, if not '0')", min_value=0, max_value=2023, value=0)

col1, col2, col3 = st.columns([4, 2, 4])

if col2.button("Predict"):
    data = {
        "name": name,
        "email": email,
        "bedrooms": bedrooms,
        "bathrooms": bathrooms,
        "sqft_living": sqft_living,
        "sqft_lot": sqft_lot,
        "floors": floors,
        "waterfront": waterfront,
        "view": view,
        "condition": condition,
        "yr_built": yr_built,
        "yr_renovated": yr_renovated
    }

    response = requests.post("http://localhost:5000/predict", json=data)
    response_data = response.json()

    if "Prediction" in response_data:
        st.success(f"Predicted House Price: ${response_data['Prediction']}")