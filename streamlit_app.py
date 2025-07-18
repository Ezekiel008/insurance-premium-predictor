# streamlit_app.py
import streamlit as st
import pandas as pd
import numpy as np
import joblib

# Load model and feature columns
model = joblib.load("best_rf_model.pkl")
feature_columns = joblib.load("model_features.pkl")

st.set_page_config(page_title="Insurance Premium Estimator", layout="centered")
st.image("banner.png", use_container_width=True)
st.title("💼 Insurance Premium Estimator")
st.markdown("Estimate your insurance premium using SecureLife's intelligent model.")

# Sidebar Inputs
st.sidebar.header("User Information")

gender = st.sidebar.selectbox("Gender", ["Male", "Female"])
marital_status = st.sidebar.selectbox("Marital Status", ["Single", "Married", "Divorced"])
education = st.sidebar.selectbox("Education Level", ["High School", "Bachelor's", "Master's", "PhD"])
occupation = st.sidebar.selectbox("Occupation", ["Employed", "Self-Employed", "Unemployed", "Unknown"])
location = st.sidebar.selectbox("Location", ["Urban", "Suburban", "Rural"])
policy_type = st.sidebar.selectbox("Policy Type", ["Basic", "Comprehensive", "Premium"])
smoking_status = st.sidebar.selectbox("Smoking Status", ["Yes", "No"])
exercise = st.sidebar.selectbox("Exercise Frequency", ["Daily", "Weekly", "Monthly", "Rarely"])
property_type = st.sidebar.selectbox("Property Type", ["House", "Apartment", "Condo"])

# Numerical Inputs
st.sidebar.header("Customer Details")
age = st.sidebar.slider("Age", 18, 100, 30)
annual_income = st.sidebar.number_input("Annual Income", min_value=1000, max_value=1000000, step=1000)
health_score = st.sidebar.slider("Health Score", 0, 100, 75)
credit_score = st.sidebar.slider("Credit Score", 300, 900, 650)
previous_claims = st.sidebar.number_input("Previous Claims", 0, 50, 0)
vehicle_age = st.sidebar.slider("Vehicle Age", 0, 30, 5)
insurance_duration = st.sidebar.slider("Insurance Duration (Years)", 1, 50, 5)
policy_age = st.sidebar.slider("Policy Age", 0, 30, 3)
dependents = st.sidebar.number_input("Number of Dependents", 0, 10, 0)

# Sidebar footer
st.sidebar.markdown("""
---
Created with by [Ezekiel Mbaya](https:www.linkedin.com/in/ezekiel-ibrahim-866a1915b/)
""")

# Create input DataFrame
input_dict = {
    'Age': age,
    'Annual Income': annual_income,
    'Health Score': health_score,
    'Credit Score': credit_score,
    'Previous Claims': previous_claims,
    'Vehicle Age': vehicle_age,
    'Insurance Duration': insurance_duration,
    'Policy Age': policy_age,
    'Number of Dependents': dependents,
    f'Gender_{gender}': 1,
    f'Marital Status_{marital_status}': 1,
    f'Education Level_{education}': 1,
    f'Occupation_{occupation}': 1,
    f'Location_{location}': 1,
    f'Policy Type_{policy_type}': 1,
    f'Smoking Status_{smoking_status}': 1,
    f'Exercise Frequency_{exercise}': 1,
    f'Property Type_{property_type}': 1
}

# Fill missing dummy columns with 0
input_df = pd.DataFrame([input_dict])
for col in feature_columns:
    if col not in input_df.columns:
        input_df[col] = 0

input_df = input_df[feature_columns]

# Prediction
if st.button("Estimate Premium"):
    prediction = model.predict(input_df)[0]
    st.success(f"Estimated Annual Premium: ₦{prediction:,.2f}")
