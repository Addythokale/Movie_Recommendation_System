import streamlit as st


def login():
    st.title("Login Page")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        # Perform authentication here
        if username == "admin" and password == "password":
            st.success("Login successful")
            return True
        else:
            st.error("Invalid username or password")

    return False
