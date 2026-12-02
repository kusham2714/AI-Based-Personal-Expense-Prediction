
import streamlit as st
import pandas as pd
from datetime import date

from analytics import show_expense_analytics
from prediction import predict_expenses
from database import create_table, add_expense, get_all_expenses


# --------------------------------
# PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="AI Expense Prediction System",
    page_icon="💰",
    layout="wide"
)


# --------------------------------
# LOAD CUSTOM CSS
# --------------------------------

def load_css():
    with open("assets/style.css") as f:
        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )

load_css()


# --------------------------------
# DATABASE INITIALIZATION
# --------------------------------

create_table()


# --------------------------------
# MAIN HEADING
# --------------------------------

st.title("💰 AI-Based Personal Expense Prediction System")

st.write(
    "Welcome to your Personal Expense Management Dashboard!"
)

st.divider()


# --------------------------------
# MONTHLY BUDGET
# --------------------------------

st.header("💰 Set Monthly Budget")

monthly_budget = st.number_input(
    "Enter Your Monthly Budget (₹)",
    min_value=0.0,
    value=10000.0,
    step=500.0
)

st.success(
    f"Your Monthly Budget is ₹{monthly_budget:,.2f}"
)

st.divider()


# --------------------------------
# ADD NEW EXPENSE
# --------------------------------

st.header("➕ Add New Expense")

with st.form("expense_form"):

    amount = st.number_input(
        "Enter Amount (₹)",
        min_value=1.0,
        step=100.0
    )

    category = st.selectbox(
        "Select Category",
        [
            "Food",
            "Travel",
            "Shopping",
            "Bills",
            "Entertainment",
            "Healthcare",
            "Education",
            "Other"
        ]
    )

    description = st.text_input(
        "Expense Description"
    )

    expense_date = st.date_input(
        "Expense Date",
        value=date.today()
    )

    submit = st.form_submit_button("Save Expense")

    if submit:

        add_expense(
            amount,
            category,
            description,
            expense_date.strftime("%Y-%m-%d")
        )

        st.success("Expense Added Successfully! 🎉")

        st.rerun()


# --------------------------------
# FETCH EXPENSE RECORDS
# --------------------------------

expenses = get_all_expenses()

if expenses:

    df = pd.DataFrame(
        expenses,
        columns=[
            "ID",
            "Amount",
            "Category",
            "Description",
            "Date"
        ]
    )

else:

    df = pd.DataFrame(
        columns=[
            "ID",
            "Amount",
            "Category",
            "Description",
            "Date"
        ]
    )


# --------------------------------
# DASHBOARD CARDS
# --------------------------------

total_expenses = df["Amount"].sum()

col1, col2, col3 = st.columns(3)

with col1:

    st.metric(
        "Total Expenses",
        f"₹{total_expenses:,.2f}"
    )

with col2:

    st.metric(
        "Monthly Budget",
        f"₹{monthly_budget:,.2f}"
    )

with col3:

    st.metric(
        "Predicted Expenses",
        "See Below"
    )


# --------------------------------
# EXPENSE HISTORY
# --------------------------------

st.divider()

st.header("📋 Expense History")

if not df.empty:

    st.dataframe(
        df,
        width="stretch",
        hide_index=True
    )

    # DOWNLOAD EXPENSE REPORT

    st.subheader("📥 Download Expense Report")

    csv_data = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="📥 Download Expense Report",
        data=csv_data,
        file_name="expense_report.csv",
        mime="text/csv",
        key="download_expense_report"
    )

else:

    st.info("No expenses added yet. Add an expense to download your report.")


# --------------------------------
# EXPENSE ANALYTICS
# --------------------------------

st.divider()

show_expense_analytics(df)


# --------------------------------
# AI EXPENSE PREDICTION
# --------------------------------

st.divider()

st.header("🤖 AI Expense Prediction")

predicted_expense = predict_expenses(df)

if predicted_expense is not None:

    st.metric(
        "Predicted Next Month Expenses",
        f"₹{predicted_expense:,.2f}"
    )

else:

    st.info(
        "Please add expenses from at least 2 different months "
        "to generate an AI prediction."
    )


# --------------------------------
# MONTHLY BUDGET ALERT
# --------------------------------

st.divider()

st.header("🚨 Monthly Budget Alert")

today = date.today()

if not df.empty:

    budget_df = df.copy()

    budget_df["Date"] = pd.to_datetime(
        budget_df["Date"]
    )

    current_month_expenses = budget_df[
        (budget_df["Date"].dt.month == today.month) &
        (budget_df["Date"].dt.year == today.year)
    ]["Amount"].sum()

    remaining_budget = (
        monthly_budget - current_month_expenses
    )

    col1, col2 = st.columns(2)

    with col1:

        st.metric(
            "Current Month Expenses",
            f"₹{current_month_expenses:,.2f}"
        )

    with col2:

        st.metric(
            "Remaining Budget",
            f"₹{remaining_budget:,.2f}"
        )

    if current_month_expenses > monthly_budget:

        st.error(
            "⚠️ You have exceeded your monthly budget!"
        )

    elif (
        monthly_budget > 0 and
        current_month_expenses >= monthly_budget * 0.8
    ):

        st.warning(
            "⚠️ Alert! You have used 80% of your monthly budget."
        )

    else:

        st.success(
            "✅ You are within your monthly budget!"
        )

else:

    st.info(
        "Add expenses to see your monthly budget status."
    )
