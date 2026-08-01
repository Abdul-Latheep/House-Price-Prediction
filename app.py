import streamlit as st
import pandas as pd
import joblib

st.set_page_config(
    page_title="House Price Prediction",
    page_icon="🏠",
    layout="wide"
) 

model = joblib.load("models/model.pkl")

st.set_page_config(
    page_title="House Price Prediction",
    layout="centered"
)
st.sidebar.title("🏠 House Price Prediction")

st.sidebar.info("""
Machine Learning Model

Algorithm:
Linear Regression

Developed by:
Abdul Latheep
""")
st.title("🏠 House Price Prediction")
st.markdown("""
### Welcome 👋

This application predicts house prices using a trained
Machine Learning Linear Regression model.

Please enter the house details below.
""")
col1, col2 = st.columns(2)

with col1:

    area = st.number_input(
        "Area (sqft)",
        min_value=500
    )

    bedrooms = st.number_input(
        "Bedrooms",
        min_value=1
    )

    bathrooms = st.number_input(
        "Bathrooms",
        min_value=1
    )

    stories = st.number_input(
        "Stories",
        min_value=1
    )

with col2:

    parking = st.number_input(
        "Parking",
        min_value=0
    )

    mainroad = st.selectbox(
        "Main Road",
        ["Yes", "No"]
    )

    guestroom = st.selectbox(
        "Guest Room",
        ["Yes", "No"]
    )

    basement = st.selectbox(
        "Basement",
        ["Yes", "No"]
    )

    hotwaterheating = st.selectbox(
        "Hot Water Heating",
        ["Yes", "No"]
    )

    airconditioning = st.selectbox(
        "Air Conditioning",
        ["Yes", "No"]
    )

    prefarea = st.selectbox(
        "Preferred Area",
        ["Yes", "No"]
    )

    furnishing = st.selectbox(
        "Furnishing Status",
        [
            "Furnished",
            "Semi-Furnished",
            "Unfurnished"
        ]
    )
mainroad = 1 if mainroad == "Yes" else 0
guestroom = 1 if guestroom == "Yes" else 0
basement = 1 if basement == "Yes" else 0
hotwaterheating = 1 if hotwaterheating == "Yes" else 0
airconditioning = 1 if airconditioning == "Yes" else 0
prefarea = 1 if prefarea == "Yes" else 0

semi = False
unfurnished = False

if furnishing == "Semi-Furnished":
    semi = True
elif furnishing == "Unfurnished":
    unfurnished = True

if st.button(
    "🏠 Predict House Price"
):

    sample = pd.DataFrame([{
        "area": area,
        "bedrooms": bedrooms,
        "bathrooms": bathrooms,
        "stories": stories,
        "mainroad": mainroad,
        "guestroom": guestroom,
        "basement": basement,
        "hotwaterheating": hotwaterheating,
        "airconditioning": airconditioning,
        "parking": parking,
        "prefarea": prefarea,
        "furnishingstatus_semi-furnished": semi,
        "furnishingstatus_unfurnished": unfurnished
    }])

    prediction = model.predict(sample)

    st.success(
    f"""
Estimated House Price

₹ {prediction[0]:,.2f}
"""
)

    st.markdown("---")

st.caption(
    "Developed using Python, Streamlit and Scikit-Learn"
)

