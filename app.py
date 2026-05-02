import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from database import create_tables
import auth, transactions

create_tables()

st.set_page_config(page_title="Smart Bank", page_icon="🏦")

# Session
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
    st.session_state.user = None

st.title("🏦 Smart Banking System")

menu = ["Login", "Signup"]
choice = st.sidebar.selectbox("Menu", menu)

# Signup
if choice == "Signup":
    user = st.text_input("Username")
    pwd = st.text_input("Password", type="password")

    if st.button("Create Account"):
        auth.signup(user, pwd)
        st.success("Account Created!")

# Login
elif choice == "Login":
    user = st.text_input("Username")
    pwd = st.text_input("Password", type="password")

    if st.button("Login"):
        if auth.login(user, pwd):
            st.session_state.logged_in = True
            st.session_state.user = user
            st.success("Login Successful!")
        else:
            st.error("Invalid Credentials")

# Dashboard
if st.session_state.logged_in:
    st.subheader(f"Welcome {st.session_state.user}")

    action = st.selectbox("Select Action", 
    ["Deposit", "Withdraw", "Balance", "History", "Transfer"])

    if action == "Deposit":
        amt = st.number_input("Amount")
        if st.button("Deposit"):
            if amt > 0:
                transactions.deposit(st.session_state.user, amt)
                st.success("Deposited!")

    elif action == "Withdraw":
        amt = st.number_input("Amount")
        if st.button("Withdraw"):
            if amt > 0:
                if transactions.get_balance(st.session_state.user) >= amt:
                    transactions.withdraw(st.session_state.user, amt)
                    st.success("Withdrawn!")
                else:
                    st.error("Insufficient Balance")

    elif action == "Balance":
        bal = transactions.get_balance(st.session_state.user)
        st.info(f"Balance: ₹{bal}")

    elif action == "Transfer":
        receiver = st.text_input("Receiver Username")
        amt = st.number_input("Amount")

        if st.button("Send"):
            if transactions.transfer(st.session_state.user, receiver, amt):
                st.success("Money Sent!")
            else:
                st.error("Transfer Failed")

    elif action == "History":
        data = transactions.get_history(st.session_state.user)

        if data:
            df = pd.DataFrame(data, columns=["User", "Type", "Amount"])
            st.write(df)

            chart = df.groupby("Type")["Amount"].sum()

            fig, ax = plt.subplots()
            chart.plot(kind="bar", ax=ax)
            st.pyplot(fig)

    if st.button("Logout"):
        st.session_state.logged_in = False
        st.session_state.user = None