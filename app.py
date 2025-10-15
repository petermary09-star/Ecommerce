import joblib
import streamlit as st
import numpy as np


Cust_model = joblib.load('Customer_model.pkl')


st.title('E-Commerce Customer Prediction App')
st.write('This app predicts the yearly amount spent by a customer based on some conditions')

st.subheader('The Yearly Amount Spent by Each Customer Based on Certain Given Conditions')

Avg_Session_Length = st.sidebar.number_input('Average Session Length', 10, 120)
Time_on_App = st.sidebar.number_input('Time spent on the App', 1, 59)
Time_on_Website = st.sidebar.number_input('Time spent on the Website', 10, 120)
Length_of_Membership = st.sidebar.select_slider('Select the length of membership', options=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15])

inputs = np.array([Avg_Session_Length,Time_on_App,Time_on_Website,Length_of_Membership]).reshape(1, -1)

result =Cust_model.predict(inputs)

if st.button('Predict'):
    st.write(f"The Yearly Amount Spent is: {result}")

