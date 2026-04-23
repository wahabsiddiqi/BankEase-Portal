import streamlit as st
st.title("🔥 ADVANCED VERSION 🔥")

import json
import random
import string
from pathlib import Path


# ------------------ Backend ------------------

class Bank:
    database = "data.json"
    data = []

    if Path(database).exists():
        with open(database) as f:
            data = json.load(f)

    @classmethod
    def update(cls):
        with open(cls.database, "w") as f:
            json.dump(cls.data, f, indent=4)

    @classmethod
    def generate_account(cls):
        chars = random.choices(string.ascii_letters + string.digits, k=6)
        return "".join(chars)

    @classmethod
    def find_user(cls, acc, pin):
        return [i for i in cls.data if i["accountNo."] == acc and i["pin"] == pin]


# ------------------ UI ------------------

st.title("🏦 Bank Management System")

menu = st.sidebar.selectbox(
    "Select Option",
    ["Create Account", "Deposit", "Withdraw", "Show Details"]
)

# ---------- CREATE ACCOUNT ----------

if menu == "Create Account":

    name = st.text_input("Name")
    age = st.number_input("Age", min_value=1, max_value=100)
    email = st.text_input("Email")
    pin = st.number_input("4 Digit PIN", min_value=1000, max_value=9999)

    if st.button("Create Account"):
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
            Bank.update()

            st.success("Account Created Successfully!")
            st.write(account)

# ---------- DEPOSIT ----------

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
            Bank.update()
            st.success("Amount Deposited")

# ---------- WITHDRAW ----------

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
            Bank.update()
            st.success("Amount Withdrawn")

# ---------- SHOW DETAILS ----------

elif menu == "Show Details":

    acc = st.text_input("Account Number")
    pin = st.number_input("PIN", step=1)

    if st.button("Show"):
        user = Bank.find_user(acc, pin)

        if not user:
            st.error("User not found")
        else:
            st.write(user[0])

