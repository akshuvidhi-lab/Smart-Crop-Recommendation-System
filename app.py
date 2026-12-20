import streamlit as st
import pickle

model = pickle.load(open('crop_model.pkl','rb'))

st.title("🌾 Smart Crop Recommendation System")
st.write("Mitti aur mausam ke data se pata karo kaunsi fasal best hai")

N = st.number_input("Nitrogen (N)", 0, 140, 90)
P = st.number_input("Phosphorus (P)", 5, 145, 42)
K = st.number_input("Potassium (K)", 5, 205, 43)
temp = st.number_input("Temperature", 8, 44, 21)
humidity = st.number_input("Humidity", 14, 100, 82)
ph = st.number_input("pH Value", 3.5, 10.0, 6.5)
rainfall = st.number_input("Rainfall", 20, 300, 202)

if st.button("Recommend Crop"):
    pred = model.predict([[N,P,K,temp,humidity,ph,rainfall]])[0]
    st.success(f"Aapke liye best fasal hai: {pred.upper()}")