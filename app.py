import streamlit as st
import pickle
import pandas as pd

# Load Model
model = pickle.load(open("lasso_model.pkl", "rb"))

st.title("Energy Efficiency Prediction")
st.write("Predict Heating Load using Lasso Regression")

# Inputs

X1 = st.number_input("Relative Compactness", value=0.80)
X2 = st.number_input("Surface Area", value=600.0)
X3 = st.number_input("Wall Area", value=300.0)
X4 = st.number_input("Roof Area", value=150.0)
X5 = st.number_input("Overall Height", value=3.5)
X6 = st.number_input("Orientation", min_value=2, max_value=5, value=2)
X7 = st.number_input("Glazing Area", value=0.25)
X8 = st.number_input("Glazing Area Distribution", min_value=0, max_value=5, value=0)

if st.button("Predict"):

    input_data = pd.DataFrame([[

        X1,
        X2,
        X3,
        X4,
        X5,
        X6,
        X7,
        X8

    ]])

    prediction = model.predict(input_data)[0]

    st.success(f"Predicted Heating Load : {prediction:.2f}")