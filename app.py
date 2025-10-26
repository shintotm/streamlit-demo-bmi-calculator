import streamlit as st

# Page Configuration
st.set_page_config(
    page_title="BMI Calculator",
    page_icon=" ⚕️ ",
    layout="centered"

)

# Title and description
st.title("⚕️ BMI Calculator")
st.write("Calculate your Body Mass Index and get health recommendations l")

# Create two columns for input
col1, col2 = st.columns(2)

with col1:
    weight = st.number_input(
        "Weight (Kg)",
        min_value=1.0,
        max_value=300.0,
        value=70.0,
        step=0.5
    )

with col2:
    height = st.number_input(
        "Height (cm)",
        min_value=50.0,
        max_value=250.0,
        value=170.0,
        step=0.5

    )

# Calculate BMI button
if st.button("Calculate BMI", type="primary"):
    height_m = height / 100
    bmi = weight / (height_m **2)

    st.subheader("Results")

    # Show BMI value with nice formatting
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.metric(label="Your BMI", value=f"{bmi:.1f}")

    # Determaine the category and provide advice
    if bmi < 18.5:
        category = "Underweight"
        color = "blue"
        advice = "You may need to gain weight. Consult a healthcare provider."
    elif 18.5 <= bmi < 25:
        category = "Normal weight"
        color = "green"
        advice = "Great! You're in a healthy weight range. Keep it up!"
    elif 25 <= bmi < 30:
        category = "Overweight"
        color = "orange"
        advice = "Consider a balanced diet and regular exercise."
    else:
        category = "Obese"
        color = "red"
        advice = "It's recommended to consult with a healthcare provider."

    # Display category
    if color == "green":
        st.success(f"Category: {category}")
    elif color == "blue":
        st.info(f"Category: {category}")
    elif color == "orange":
        st.warning(f"Categroy: {category}")
    else:
        st.error(f"Category: {category}")

    # Display advice
    st.write(f"**Advice:** {advice}")

st.subheader("BMI Scale Reference")
reference_data = {
        "Category": ["Underweight", "Normal", "Overweight", "Obese"],
        "BMI Range": ["< 18.5", "18.5 - 24.9", "25.0 - 29.9", "≥ 30.0"]
    }

st.table(reference_data)

# Add disclaimer
st.divider()
st.caption("⚠️ Disclaimer: This calculator is for informational purpose only."
           " Consult a healthcare professional for medical advice.")