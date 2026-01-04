import streamlit as st
import numpy as np
import pandas as pd
import joblib

# Load trained model and feature list
model = joblib.load("titanic_gnb_model.pkl")
features = joblib.load("titanic_features.pkl")

# App title
st.title("🚢 Titanic Survival Prediction")
st.write("Predict whether a passenger survived the Titanic disaster")

# User inputs
p_class = st.selectbox("Passenger Class", [1, 2, 3])
sex = st.selectbox("Sex", ["Male", "Female"])
age = st.number_input("Age", min_value=0, max_value=100, value=25)
fare = st
