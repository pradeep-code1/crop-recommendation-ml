import streamlit as st
import pickle
import numpy as np

model = pickle.load(open("crop_model.pkl","rb"))

st.title(" Crop Prediction System")

nitrogen = st.number_input("Nitrogen")
phosphorus = st.number_input("Phosphorus")
potassium = st.number_input("Potassium")
temperature = st.number_input("Temperature")
humidity = st.number_input("Humidity")
ph = st.number_input("pH")
rainfall = st.number_input("Rainfall")
area = st.number_input("Area")

if st.button("Predict Crop"):
    
    input_data = np.array([[nitrogen, phosphorus, potassium, temperature, humidity, ph, rainfall, area]])
    
    prediction = model.predict(input_data)
    
    st.success(f"Recommended Crop: {prediction[0]}")