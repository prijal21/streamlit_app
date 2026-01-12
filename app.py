import streamlit as st

st.title("Data Science App")

# Input features from the user

st.sidebar.header("Input Features")

age = st.sidebar.slider("Age", 0, 100, step=1)
gender = st.sidebar.selectbox("Gender", ["Male", "Female"])

print(f"The given age is: {age}")
print(age,gender)

prediction = "Yes"
st.subheader("Prediction Result")
st.write(f'Prediction: {prediction}')