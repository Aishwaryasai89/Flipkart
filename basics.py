import streamlit as st
from datetime import date,time 

st.title("Welcome to Streamlit Deployment")


fav_sport = st.selectbox(
    "What is your favorite sport?",
    ["Cricket", "Chess", "Badminton", "Hockey"]
)
st.write(f"My favorite sport is: {fav_sport}")


st.header("MultiSelect box")
fav_sports = st.multiselect(
    "Select your favorite sports",
    ["Cricket", "Chess", "Badminton", "Hockey"]
)
st.write(f"My favorite sports are: {fav_sports}")


st.header("Select Slider")
review = st.select_slider(
    "Movie rating",
    ["Worst", "Bad", "Average", "Good", "Best"]
)
st.write(f"Movie rating: {review}")

st.header("text input")
name = st.text_input("What is your name")
st.write(f"My name is :{name}")

st.header("Text Area")
feedback = st.text_area("write your feedback here: ")
st.write(f"My feedback is: {feedback}")

st.header("number input")
age =  st.number_input("What is your age",min_value = 0,max_value =100)
st.write(f"My age is :{age}")

st.header("date")
dob = st.date_input("what is your date of birth")
st.write(f"my dob is on {dob}")