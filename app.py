import streamlit as st
import pickle
import pandas as pd

# Load model bundle
bundle = pickle.load(open("medical_cost_model.pkl", "rb"))
model = bundle["model"]
features = bundle["features"]

st.title("Annual Medical Cost Prediction")

# -------- USER INPUTS --------
age = st.number_input("Age", 1, 100, 40)
bmi = st.number_input("BMI", 10.0, 50.0, 25.0)
daily_steps = st.number_input("Daily Steps", 500, 30000, 6000)
sleep_hours = st.number_input("Sleep Hours", 1.0, 12.0, 7.0)
stress_level = st.slider("Stress Level", 1, 10, 5)

doctor_visits = st.number_input("Doctor Visits / Year", 0, 20, 2)
hospital_admissions = st.number_input("Hospital Admissions", 0, 10, 0)
medication_count = st.number_input("Medication Count", 0, 20, 1)
insurance_coverage = st.slider("Insurance Coverage (%)", 0, 100, 70)
previous_year_cost = st.number_input("Previous Year Cost", 0.0, 500000.0, 10000.0)

gender = st.selectbox("Gender", ["Male", "Female"])
smoker = st.selectbox("Smoker", ["Yes", "No"])
physical_activity = st.selectbox("Physical Activity", ["Low", "Medium", "High"])
insurance_type = st.selectbox("Insurance Type", ["Private", "Public", "None"])
city_type = st.selectbox("City Type", ["Urban", "Semi-Urban", "Rural"])

diabetes = st.selectbox("Diabetes", ["No", "Yes"])
hypertension = st.selectbox("Hypertension", ["No", "Yes"])
heart_disease = st.selectbox("Heart Disease", ["No", "Yes"])
asthma = st.selectbox("Asthma", ["No", "Yes"])

# -------- CREATE INPUT DATAFRAME --------
input_data = pd.DataFrame(0, index=[0], columns=features)

# Numerical
input_data["age"] = age
input_data["bmi"] = bmi
input_data["daily_steps"] = daily_steps
input_data["sleep_hours"] = sleep_hours
input_data["stress_level"] = stress_level
input_data["doctor_visits_per_year"] = doctor_visits
input_data["hospital_admissions"] = hospital_admissions
input_data["medication_count"] = medication_count
input_data["insurance_coverage_pct"] = insurance_coverage
input_data["previous_year_cost"] = previous_year_cost

# Binary
input_data["diabetes"] = 1 if diabetes == "Yes" else 0
input_data["hypertension"] = 1 if hypertension == "Yes" else 0
input_data["heart_disease"] = 1 if heart_disease == "Yes" else 0
input_data["asthma"] = 1 if asthma == "Yes" else 0

# One-hot categorical
if gender == "Male":
    input_data["gender_Male"] = 1
if smoker == "Yes":
    input_data["smoker_Yes"] = 1
if physical_activity == "Medium":
    input_data["physical_activity_level_Medium"] = 1
elif physical_activity == "High":
    input_data["physical_activity_level_High"] = 1
if insurance_type == "Private":
    input_data["insurance_type_Private"] = 1
elif insurance_type == "Public":
    input_data["insurance_type_Public"] = 1
if city_type == "Semi-Urban":
    input_data["city_type_Semi-Urban"] = 1
elif city_type == "Urban":
    input_data["city_type_Urban"] = 1

st.write("Model Input Data")
st.write(input_data)

# -------- PREDICTION --------
if st.button("Predict Annual Medical Cost"):
    prediction = model.predict(input_data)
    st.success(f"Estimated Annual Medical Cost: ₹ {prediction[0]:,.2f}")
