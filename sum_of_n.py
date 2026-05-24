import streamlit as st
import numpy as np

# 1. Check if user is already logged in
if 'logged_in' not in st.session_state:
    st.session_state.logged_in = False

# 2. Create a login form
if not st.session_state.logged_in:
    st.title("Login")
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    
    if st.button("Login"):
        if username == "charanvadla" and password == "charan041237":
            st.session_state.logged_in = True
            st.rerun() # <-- THIS IS THE MAGIC COMMAND
        elif username == "bhoomajashwant" and password == "bhooma1234":
            st.session_state.logged_in = True
            st.rerun() # <-- AND HERE
        else:
            st.error("Invalid username or password.")

# 3. The Main App
else:
    # Notice everything below is indented under the 'else:'
    n = st.number_input("Enter a number", min_value=1, max_value=99999999999, value=100)
    
    sum_of_n = n * (n + 1) / 2
    
    st.write("The sum of the first", n, "natural numbers is:", sum_of_n)
    
    # Adding a logout button so you don't get stuck!
    st.write("---")
    if st.button("Logout"):
        st.session_state.logged_in = False
        st.rerun()




