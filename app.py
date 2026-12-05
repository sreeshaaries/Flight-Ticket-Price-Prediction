import streamlit as st
import pandas as pd
import joblib

# Page configuration
st.set_page_config(
    page_title="Flight Price Predictor",
    page_icon="✈️",
    layout="wide"
)

# Dashboard title
st.title("✈️ Flight Ticket Price Prediction")
st.write("Predict flight ticket prices using Machine Learning.")

# Load model safely
try:
    model = joblib.load(r"C:\Users\srees\flight_price_model.pkl")
    st.success("Machine Learning model loaded successfully!")
except Exception as e:
    st.error(f"Model loading error: {e}")
    st.stop()

# Sidebar
st.sidebar.header("Flight Details")

airline = st.sidebar.selectbox(
    "Airline",
    ["Indigo", "Air India", "Vistara", "SpiceJet", "GO FIRST"]
)

source_city = st.sidebar.selectbox(
    "Source City",
    ["Delhi", "Mumbai", "Bangalore", "Chennai", "Kolkata", "Hyderabad"]
)

destination_city = st.sidebar.selectbox(
    "Destination City",
    ["Mumbai", "Delhi", "Bangalore", "Chennai", "Kolkata", "Hyderabad"]
)

departure_time = st.sidebar.selectbox(
    "Departure Time",
    ["Early Morning", "Morning", "Afternoon", "Evening", "Night", "Late Night"]
)

arrival_time = st.sidebar.selectbox(
    "Arrival Time",
    ["Early Morning", "Morning", "Afternoon", "Evening", "Night", "Late Night"]
)

stops = st.sidebar.selectbox(
    "Number of Stops",
    ["zero", "one", "two_or_more"]
)

flight_class = st.sidebar.selectbox(
    "Class",
    ["Economy", "Business"]
)

duration = st.sidebar.number_input(
    "Duration (hours)", min_value=0.5,
    max_value=30.0, value=2.5
)

days_left = st.sidebar.number_input(
    "Days Left Before Departure",
    min_value=1, max_value=50, value=15
)

# Prediction
if st.sidebar.button("Predict Ticket Price"):

    input_data = pd.DataFrame({
        "airline": [airline],
        "source_city": [source_city],
        "departure_time": [departure_time],
        "stops": [stops],
        "arrival_time": [arrival_time],
        "destination_city": [destination_city],
        "class": [flight_class],
        "duration": [duration],
        "days_left": [days_left]
    })

    try:
        prediction = model.predict(input_data)

        st.success("Prediction completed!")

        st.metric(
            "Estimated Flight Ticket Price",
            f"₹ {prediction[0]:,.2f}"
        )

    except Exception as e:
        st.error(f"Prediction error: {e}")
