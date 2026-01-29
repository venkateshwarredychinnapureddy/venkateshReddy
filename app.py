import streamlit as st

# Title and description
st.title("Streamlit Input Demo")
st.write("This app shows how to collect user input in Streamlit.")

# Text input
name = st.text_input("Enter your name")

# Number input
age = st.number_input("Enter your age", min_value=0, max_value=120)

# Dropdown (selectbox)
color = st.selectbox("Pick a color", ["Red", "Green", "Blue"])

# Radio buttons
gender = st.radio("Select gender", ["Male", "Female", "Other"])

# Checkbox
subscribe = st.checkbox("Subscribe to newsletter")

# Slider
level = st.slider("Select your skill level", 0, 10, 5)

# File uploader
file = st.file_uploader("Upload a file", type=["csv", "txt", "xlsx"])

# Display results
st.write("### Results")
st.write(f"👤 Name: {name}")
st.write(f"🎂 Age: {age}")
st.write(f"🎨 Favorite Color: {color}")
st.write(f"⚧ Gender: {gender}")
st.write(f"📬 Subscribed: {subscribe}")
st.write(f"📊 Skill Level: {level}")

if file is not None:
    st.write("📂 Uploaded file name:", file.name)
