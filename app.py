import streamlit as st
import pandas as pd

st.title("SmartCart Recommendation System")

st.write("Welcome to SmartCart!")

user_input = st.text_input("Enter product name")

if user_input:
    st.write(f"Showing recommendations for {user_input}")