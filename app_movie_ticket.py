import streamlit as st

st.title("Movie Ticket Booking System")

try:
    name = st.text_input("Enter your name")
    movie = st.selectbox("Select Movie", ["Avengers", "Kung Fu Panda", "Frozen"])
    time = st.selectbox("Select Show Time", ["10:00 AM", "2:00 PM", "8:00 PM"])
    seat = st.radio("Select Seat Type", ["Standard", "Premium"])

    if st.button("Book Ticket"):
        if name.strip() == "":
            st.error("Customer name cannot be empty")
        else:
            st.success("Ticket booked successfully")
            st.text("----Booking Summary-----")
            st.text(f"Customer Name: {name}")
            st.text(f"Movie Title: {movie}")
            st.text(f"Show Time: {time}")
            st.text(f"Seat Type: {seat}")

except Exception as e:
    st.error("An error occurred: " + str(e))