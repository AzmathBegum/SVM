import streamlit as st
import pandas as pd
import pickle
import joblib

# Load model
model = joblib.load("model.pkl")

# Load scaler if used
try:
    scaler = pickle.load(open("scaler.pkl", "rb"))
    scaler_available = True
except:
    scaler_available = False

st.set_page_config(page_title="Happiness Prediction App")

st.title("Happiness Prediction App")
st.write("Enter the details below to predict whether a person is happy or not.")

# User Inputs
infoavail = st.slider("Information Availability", 1, 5, 3)
housecost = st.slider("House Cost", 1, 5, 3)
schoolquality = st.slider("School Quality", 1, 5, 3)
policetrust = st.slider("Police Trust", 1, 5, 3)
streetquality = st.slider("Street Quality", 1, 5, 3)
events = st.slider("Events", 1, 5, 3)

# Create dataframe
input_data = pd.DataFrame({
    'infoavail': [infoavail],
    'housecost': [housecost],
    'schoolquality': [schoolquality],
    'policetrust': [policetrust],
    'streetquality': [streetquality],
    'ëvents': [events]
})

# Scaling if scaler exists
if scaler_available:
    input_data = scaler.transform(input_data)

# Prediction
if st.button("Predict Happiness"):
    prediction = model.predict(input_data)[0]

    if prediction == 1:
        st.success("Prediction: Happy ")
    else:
        st.error("Prediction: Not Happy ")