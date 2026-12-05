# app.py - the web app that Streamlit Community Cloud will run
import streamlit as st          # builds the web page
import pandas as pd             # builds the one-row input table
import joblib                   # loads the saved model file

# Load the trained model that we saved from the notebook
model = joblib.load("processing_time_model.joblib")

# Page title and short description
st.title("Processing Time Estimator")
st.write("Enter the number of verification steps to estimate how many days a transaction will take.")

# Input box for the number of verification steps
steps = st.number_input("Number of verification steps", min_value=0, max_value=50, value=5, step=1)

# When the button is clicked, make and show the prediction
if st.button("Estimate"):
    new_transaction = pd.DataFrame({"verification_steps": [steps]})
    days = round(model.predict(new_transaction)[0], 1)
    st.success(f"Estimated processing time: {days} days")
    if steps < 1 or steps > 10:
        st.warning("Our records only cover 1 to 10 verification steps, so this estimate may not be reliable.")
