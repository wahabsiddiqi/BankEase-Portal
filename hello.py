import streamlit as st
from hello import Bank   # if backend file name is bank_backend.py


st.title("🏦 Simple Bank Management System")

menu = st.sidebar.selectbox(
    "Select Option",
    [
        "Create Account",
        "Deposit",
        "Withdraw",
        "Show Details",
        "Delete Account",
    ],
)

# ---------------- CREATE ACCOUNT ----------------

if menu == "Create Account":

    st.subheader("Create New Account")

    name = st.text_input("Name")
    age = st.number_input("Age", min_value=1, max_value=100)
    email = st.text_input("Email")
    pin = st.number_input("4 Digit PIN", min_value=1000, max_value=9999)

    if st.button("Create"):
        if age < 18:
            st.error("Age must be 18+")
        else:
            account = {
                "name": name,
                "age": age,
                "email": email,
                "pin": pin,
                "accountNo.": Bank.generate_account(),
                "balance": 0,
            }

            Bank.data.append(account)
            Bank._update()

            st.success("Account Created Successfully!")
            st.write(account)

# ---------------- DEPOSIT ----------------

elif menu == "Deposit":

    acc = st.text_input("Account Number")
    pin = st.number_input("PIN", step=1)
    amount = st.number_input("Amount", min_value=1)

    if st.button("Deposit"):
        user = Bank.find_user(acc, pin)

        if not user:
            st.error("User not found")
        else:
            user[0]["balance"] += amount
            Bank._update()
            st.success("Amount Deposited")

# ---------------- WITHDRAW ----------------

elif menu == "Withdraw":

    acc = st.text_input("Account Number")
    pin = st.number_input("PIN", step=1)
    amount = st.number_input("Amount", min_value=1)

    if st.button("Withdraw"):
        user = Bank.find_user(acc, pin)

        if not user:
            st.error("User not found")
        elif user[0]["balance"] < amount:
            st.error("Insufficient Balance")
        else:
            user[0]["balance"] -= amount
            Bank._update()
            st.success("Amount Withdrawn")

# ---------------- SHOW DETAILS ----------------

elif menu == "Show Details":

    acc = st.text_input("Account Number")
    pin = st.number_input("PIN", step=1)

    if st.button("Show"):
        user = Bank.find_user(acc, pin)

        if not user:
            st.error("User not found")
        else:
            st.write(user[0])

# ---------------- DELETE ----------------

elif menu == "Delete Account":

    acc = st.text_input("Account Number")
    pin = st.number_input("PIN", step=1)

    if st.button("Delete"):
        user = Bank.find_user(acc, pin)

        if not user:
            st.error("User not found")
        else:
            Bank.data.remove(user[0])
            Bank._update()
            st.success("Account Deleted")
