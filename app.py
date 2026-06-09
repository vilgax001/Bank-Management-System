import streamlit as st
import pandas as pd
from bank import Bank

st.set_page_config(
    page_title="Smart Bank",
    page_icon="🏦",
    layout="wide"
)

st.markdown("""
<style>
.block-container{
    padding-top:2rem;
}
div[data-testid="metric-container"]{
    background:#f0f2f6;
    padding:15px;
    border-radius:12px;
}
</style>
""", unsafe_allow_html=True)

st.title("🏦 Smart Banking System")

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "account_no" not in st.session_state:
    st.session_state.account_no = None

menu = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Create Account",
        "Login",
        "Admin View"
    ]
)

# Dashboard
if menu == "Dashboard":

    data = Bank.load_data()

    total_accounts = len(data)
    total_balance = sum(acc["balance"] for acc in data)

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "👥 Total Accounts",
            total_accounts
        )

    with col2:
        st.metric(
            "💰 Total Balance",
            f"₹{total_balance}"
        )

    if data:
        df = pd.DataFrame(data)

        st.subheader("Bank Analytics")

        chart_df = df[["name", "balance"]]

        st.bar_chart(
            chart_df.set_index("name")
        )

# Create Account
elif menu == "Create Account":

    st.subheader("📝 Create New Account")

    name = st.text_input("Name")
    age = st.number_input(
        "Age",
        min_value=18
    )
    email = st.text_input("Email")
    pin = st.text_input(
        "PIN",
        type="password"
    )

    if st.button("Create Account"):

        if not name or not email or not pin:
            st.error("Fill all fields")
        else:

            acc = Bank.create_account(
                name,
                age,
                email,
                int(pin)
            )

            st.success(
                f"Account Created Successfully!\n\nAccount No: {acc}"
            )

# Login
elif menu == "Login":

    if not st.session_state.logged_in:

        st.subheader("🔐 Login")

        account_no = st.number_input(
            "Account Number",
            min_value=0
        )

        pin = st.text_input(
            "PIN",
            type="password"
        )

        if st.button("Login"):

            user = Bank.login(
                int(account_no),
                int(pin)
            )

            if user:

                st.session_state.logged_in = True
                st.session_state.account_no = account_no

                st.rerun()

            else:
                st.error("Invalid Credentials")

    else:

        user = Bank.get_user(
            st.session_state.account_no
        )

        st.success(
            f"Welcome {user['name']}"
        )

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "Account Number",
                user["accountNo"]
            )

        with col2:
            st.metric(
                "Balance",
                f"₹{user['balance']}"
            )

        with col3:
            st.metric(
                "Age",
                user["age"]
            )

        tab1, tab2, tab3 = st.tabs(
            [
                "Deposit",
                "Withdraw",
                "Transactions"
            ]
        )

        with tab1:

            amount = st.number_input(
                "Deposit Amount",
                min_value=1
            )

            if st.button("Deposit Money"):

                Bank.deposit(
                    user["accountNo"],
                    amount
                )

                st.success("Money Deposited")
                st.rerun()

        with tab2:

            amount = st.number_input(
                "Withdraw Amount",
                min_value=1,
                key="withdraw"
            )

            if st.button("Withdraw Money"):

                if Bank.withdraw(
                    user["accountNo"],
                    amount
                ):

                    st.success("Money Withdrawn")
                    st.rerun()

                else:
                    st.error(
                        "Insufficient Balance"
                    )

        with tab3:

            tx = user["transactions"]

            if tx:

                df = pd.DataFrame(tx[::-1])

                st.dataframe(
                    df,
                    use_container_width=True
                )

            else:
                st.info(
                    "No Transactions Yet"
                )

        st.divider()

        col1, col2 = st.columns(2)

        with col1:

            if st.button(
                "Logout",
                use_container_width=True
            ):

                st.session_state.logged_in = False
                st.session_state.account_no = None
                st.rerun()

        with col2:

            if st.button(
                "Delete Account",
                use_container_width=True
            ):

                Bank.delete_account(
                    user["accountNo"]
                )

                st.session_state.logged_in = False
                st.session_state.account_no = None

                st.success(
                    "Account Deleted"
                )

                st.rerun()

# Admin View
elif menu == "Admin View":

    st.subheader("📊 All Accounts")

    data = Bank.load_data()

    if data:

        df = pd.DataFrame(data)

        st.dataframe(
            df.drop(
                columns=["transactions"],
                errors="ignore"
            ),
            use_container_width=True
        )

    else:
        st.info("No Accounts Found")