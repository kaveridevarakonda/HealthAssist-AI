import streamlit as st
import pandas as pd

from prediction import predict_risk

from database import (
    create_database,
    save_prediction,
    get_predictions
)


# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="HealthAssist AI",
    page_icon="🏥",
    layout="wide"
)


# =====================================================
# CREATE DATABASE
# =====================================================

create_database()


# =====================================================
# HEADER
# =====================================================

st.title("🏥 HealthAssist AI")

st.subheader(
    "Intelligent Healthcare Risk Prediction System"
)

st.info(
    "This is an educational machine learning project. "
    "It is not a medical diagnosis system."
)


# =====================================================
# SIDEBAR
# =====================================================

st.sidebar.title("HealthAssist AI")

page = st.sidebar.radio(
    "Choose a page",
    [
        "🏠 Prediction",
        "📊 Prediction History",
        "ℹ️ About Project"
    ]
)


# =====================================================
# PAGE 1 - PREDICTION
# =====================================================

if page == "🏠 Prediction":

    st.header("🧑‍⚕️ Enter Health Information")

    col1, col2 = st.columns(2)


    # -----------------------------------------------
    # COLUMN 1
    # -----------------------------------------------

    with col1:

        age = st.number_input(
            "Age",
            min_value=1,
            max_value=100,
            value=30
        )


        blood_pressure = st.number_input(
            "Blood Pressure",
            min_value=70,
            max_value=200,
            value=120
        )


    # -----------------------------------------------
    # COLUMN 2
    # -----------------------------------------------

    with col2:

        cholesterol = st.number_input(
            "Cholesterol",
            min_value=100,
            max_value=350,
            value=180
        )


        bmi = st.number_input(
            "BMI",
            min_value=10.0,
            max_value=50.0,
            value=22.0,
            step=0.1
        )


    st.divider()


    # =================================================
    # PREDICT BUTTON
    # =================================================

    if st.button(
        "🔍 Predict Risk",
        use_container_width=True
    ):

        # Make prediction

        prediction, probability = predict_risk(
            age,
            blood_pressure,
            cholesterol,
            bmi
        )


        # Save prediction

        save_prediction(
            age,
            blood_pressure,
            cholesterol,
            bmi,
            int(prediction),
            float(probability)
        )


        # =================================================
        # RESULT
        # =================================================

        st.header("📋 Prediction Result")


        if prediction == 1:

            st.warning(
                f"⚠️ Higher predicted risk\n\n"
                f"Probability: {probability * 100:.2f}%"
            )

        else:

            st.success(
                f"✅ Lower predicted risk\n\n"
                f"Probability: {probability * 100:.2f}%"
            )


        # =================================================
        # INPUT SUMMARY
        # =================================================

        st.subheader("Patient Input Summary")


        result = pd.DataFrame({

            "Parameter": [
                "Age",
                "Blood Pressure",
                "Cholesterol",
                "BMI"
            ],

            "Value": [
                age,
                blood_pressure,
                cholesterol,
                bmi
            ]

        })


        st.table(result)


        # =================================================
        # PROBABILITY CHART
        # =================================================

        st.subheader("📊 Risk Probability")


        probability_data = pd.DataFrame({

            "Risk Level": [
                "Lower Risk",
                "Higher Risk"
            ],

            "Probability": [
                (1 - probability) * 100,
                probability * 100
            ]

        })


        st.bar_chart(
            probability_data.set_index(
                "Risk Level"
            )
        )


# =====================================================
# PAGE 2 - HISTORY
# =====================================================

elif page == "📊 Prediction History":

    st.header("📊 Prediction History")


    records = get_predictions()


    if len(records) == 0:

        st.info(
            "No prediction history available."
        )


    else:

        history = pd.DataFrame(
            records,

            columns=[
                "ID",
                "Age",
                "Blood Pressure",
                "Cholesterol",
                "BMI",
                "Prediction",
                "Probability",
                "Date"
            ]
        )


        # Convert prediction number
        # into readable text

        history["Prediction"] = (
            history["Prediction"]
            .map({
                0: "Lower Risk",
                1: "Higher Risk"
            })
        )


        # Convert probability to percentage

        history["Probability"] = (
            history["Probability"] * 100
        ).round(2)


        st.dataframe(
            history,
            use_container_width=True
        )


# =====================================================
# PAGE 3 - ABOUT
# =====================================================

elif page == "ℹ️ About Project":

    st.header("ℹ️ About HealthAssist AI")


    st.write("""
    HealthAssist AI is an educational machine learning
    application designed to demonstrate a healthcare
    risk prediction workflow.

    The system uses a Random Forest classification model
    to analyze selected input parameters and generate a
    predicted risk level.
    """)


    st.subheader("🛠️ Technologies Used")


    st.markdown("""
    - Python
    - Pandas
    - NumPy
    - Scikit-learn
    - Streamlit
    - SQLite
    - Machine Learning
    """)


    st.subheader("📚 Project Modules")


    st.markdown("""
    1. Data preprocessing
    2. Machine learning model training
    3. Risk prediction
    4. Prediction probability
    5. Database storage
    6. Prediction history
    7. Interactive dashboard
    """)


    st.warning(
        "This application is for educational purposes "
        "only and should not be used for medical diagnosis."
    )


# =====================================================
# FOOTER
# =====================================================

st.divider()

st.caption(
    "HealthAssist AI | Machine Learning Project"
)