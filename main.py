import streamlit as st

# Title and description
st.title("👋 Simple Streamlit App")
st.write("This is a basic Streamlit app to get you started!")

# Input section
name = st.text_input("Enter your name:")

# Button and output
if st.button("Say Hello"):
    if name:
        st.success(f"Hello, {name}! 👋 Welcome to Streamlit!")
    else:
        st.warning("Please enter your name first!")

# Extra feature: slider
age = st.slider("Select your age:", 1, 100, 25)
st.write(f"You selected: {age} years old.")
