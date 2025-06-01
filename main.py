import base64

import streamlit as st
import random

# from plite import user_choice

st.write("This is Rock,Paper,Scissors Game")
choice= ["Rock","Paper","Scissors"]
if 'machine_input' not in st.session_state:
    st.session_state.machine_input=random.choice(choice)
    st.session_state.game_is_on = False

st.markdown(
    """
    <style>
    .stApp {
        background-image: url("https://www.transparenttextures.com/patterns/paper-fibers.png");
        background-size: cover;
        background-repeat: repeat;
        background-attachment: fixed;
    }
    </style>
    """,
    unsafe_allow_html=True
)
user_input=st.radio("Choices",choice)
st.write(f"You chose {user_input} , Click on Submit button to proceed")
# print(user_input)
if st.button("Submit") and not st.session_state.game_is_on:
    if (user_input == "Rock" and st.session_state.machine_input == "Paper") or (
            user_input == "Paper" and st.session_state.machine_input == "Scissors") or (
            user_input == "Scissors" and st.session_state.machine_input == "Rock"):
        st.write(f"You Chose {user_input} and machine choice {st.session_state.machine_input} Means you Lose. ")
    if (st.session_state.machine_input == "Rock" and user_input == "Paper") or (
            st.session_state.machine_input == "Paper" and user_input == "Scissors") or (
            st.session_state.machine_input =="Scissors" and user_input == "Rock"):
        st.write(f"You Chose {user_input} and machine choice {st.session_state.machine_input} Means you Win. ")
    if st.session_state.machine_input==user_input:
        st.write(f"You Chose {user_input} and machine choice {st.session_state.machine_input} Means Match draws.")
    if st.button("Restart") and not st.session_state.game_is_on:
        st.session_state.machine_input = random.choice(choice)
        st.session_state.game_is_on = False

