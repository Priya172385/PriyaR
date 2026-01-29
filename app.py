import streamlit as st

st.title("Hello, Streamlit!")
st.write("This is a simple Streamlit app.")

name = st.text_input("What's your name?")
if name:
    st.success(f"Nice to meet you, {name}!")
