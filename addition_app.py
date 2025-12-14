import streamlit as st
st.title("Addition application")
a=st.number_input("Enter number one")
b=st.number_input("Enter number two")
if st.button('Adiition'):
    c=a+b
    st.success(f"Addtion is: {c}")