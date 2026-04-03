import streamlit as st
from Bank.main import Bank

bank = Bank()

st.title("🏦 Smart Banking System")

menu = ["Create Account", "Deposit", "Withdraw", "Check Details", "Delete Account"]
choice = st.sidebar.selectbox("Menu", menu)

# ---------------- CREATE ACCOUNT ----------------
if choice == "Create Account":
    st.subheader("Create New Account")

    name = st.text_input("Name")
    age = st.number_input("Age", min_value=1)
    email = st.text_input("Email")
    pin = st.text_input("4-digit PIN", type="password")

    if st.button("Create"):
        result = bank.create_account(name, age, email, pin)

        if isinstance(result, dict):
            st.success("Account Created!")
            st.write(result)
        else:
            st.error(result)

# ---------------- DEPOSIT ----------------
elif choice == "Deposit":
    st.subheader("Deposit Money")

    acc = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")
    amount = st.number_input("Amount", min_value=1)

    if st.button("Deposit"):
        st.info(bank.deposit(acc, int(pin), amount))

# ---------------- WITHDRAW ----------------
elif choice == "Withdraw":
    st.subheader("Withdraw Money")

    acc = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")
    amount = st.number_input("Amount", min_value=1)

    if st.button("Withdraw"):
        st.info(bank.withdraw(acc, int(pin), amount))

# ---------------- DETAILS ----------------
elif choice == "Check Details":
    st.subheader("Account Details")

    acc = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")

    if st.button("Check"):
        user = bank.get_details(acc, int(pin))

        if user:
            st.json(user)
        else:
            st.error("User not found")

# ---------------- DELETE ----------------
elif choice == "Delete Account":
    st.subheader("Delete Account")

    acc = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")

    if st.button("Delete"):
        st.warning(bank.delete_account(acc, int(pin)))