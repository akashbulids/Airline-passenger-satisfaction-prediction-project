import streamlit as st
import pandas as pd
import joblib


model = joblib.load("model/rf_model.pkl")
preprocessig = joblib.load("model/preprocessor.pkl")


st.title("✈️ Airline Passenger Satisfaction Prediction")
st.write("Enter passenger details below.")

st.header("Passenger Information")

col1, col2 = st.columns(2)

with col1:

    Gender = st.selectbox(
        "Gender",
        ["Male", "Female"]
    )

    Age = st.number_input(
        "Age",
        min_value=1,
        max_value=100,
        value=30
    )

    Customer_Type = st.selectbox(
        "Customer Type",
        ["Loyal Customer", "disloyal Customer"]
    )

    Type_of_Travel = st.selectbox(
        "Type of Travel",
        ["Business travel", "Personal Travel"]
    )

    Class = st.selectbox(
        "Class",
        ["Business", "Eco", "Eco Plus"]
    )

    Flight_Distance = st.number_input(
        "Flight Distance",
        min_value=0,
        value=1000
    )

    Departure_Delay = st.number_input(
        "Departure Delay",
        min_value=0,
        value=0
    )

    Arrival_Delay = st.number_input(
        "Arrival Delay",
        min_value=0,
        value=0
    )

with col2:

    Departure_Arrival_Time = st.slider(
        "Departure and Arrival Time Convenience",
        0, 5, 3
    )

    Ease_Online_Booking = st.slider(
        "Ease of Online Booking",
        0, 5, 3
    )

    Check_in_Service = st.slider(
        "Check-in Service",
        0, 5, 3
    )

    Online_Boarding = st.slider(
        "Online Boarding",
        0, 5, 3
    )

    Gate_Location = st.slider(
        "Gate Location",
        0, 5, 3
    )

    On_board_Service = st.slider(
        "On-board Service",
        0, 5, 3
    )

    Seat_Comfort = st.slider(
        "Seat Comfort",
        0, 5, 3
    )

    Leg_Room_Service = st.slider(
        "Leg Room Service",
        0, 5, 3
    )

    Cleanliness = st.slider(
        "Cleanliness",
        0, 5, 3
    )

    Food_and_Drink = st.slider(
        "Food and Drink",
        0, 5, 3
    )

    In_flight_Service = st.slider(
        "In-flight Service",
        0, 5, 3
    )

    In_flight_Wifi = st.slider(
        "In-flight Wifi Service",
        0, 5, 3
    )
    baggage_handling = st.slider(
        "baggage_handling",
        0, 5, 3)
    inflight_entertainment = st.slider(
        " inflight_entertainment",
        0, 5, 3)





input_data = pd.DataFrame({

    "Gender": [Gender],

    "Age": [Age],

    "Customer Type": [Customer_Type],

    "Type of Travel": [Type_of_Travel],

    "Class": [Class],

    "Flight Distance": [Flight_Distance],

    "Departure Delay": [Departure_Delay],

    "Arrival Delay": [Arrival_Delay],

    "Departure and Arrival Time Convenience":
        [Departure_Arrival_Time],

    "Ease of Online Booking":
        [Ease_Online_Booking],

    "Check-in Service":
        [Check_in_Service],

    "Online Boarding":
        [Online_Boarding],

    "Gate Location":
        [Gate_Location],

    "On-board Service":
        [On_board_Service],

    "Seat Comfort":
        [Seat_Comfort],

    "Leg Room Service":
        [Leg_Room_Service],

    "Cleanliness":
        [Cleanliness],

    "Food and Drink":
        [Food_and_Drink],

    "In-flight Service":
        [In_flight_Service],

    "In-flight Wifi Service":
        [In_flight_Wifi],
     "Baggage Handling": [baggage_handling],
     "In-flight Entertainment": [inflight_entertainment]    
})



# -----------------------------
# Prediction
# -----------------------------

if st.button("🔮 Predict Satisfaction"):

 # Convert numeric input columns to float
    input_data = input_data.astype({col: "float64" for col in input_data.select_dtypes(include=["int64"]).columns})

    X_input = preprocessig.transform(input_data)


    # Step 2: Predict
    prediction = model.predict(X_input)

    st.subheader("Prediction Result")

    if prediction[0] == "Satisfied":
        st.success("😊 Passenger is Satisfied")
    else:
        st.warning("😐 Passenger is Neutral or Dissatisfied")

    st.write("Prediction:", prediction[0])