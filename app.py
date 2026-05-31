import streamlit as st
st.title("Streamlit on Layero")
st.write("If you can read this rendered, the runtime worked.")
n = st.slider("Pick a number", 0, 100, 42)
st.write("You picked", n)
