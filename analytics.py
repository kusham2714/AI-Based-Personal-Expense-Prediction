
import pandas as pd
import plotly.express as px
import streamlit as st


def show_expense_analytics(df):

    st.header("📊 Expense Analytics")

    if df.empty:
        st.info("Add expenses to see analytics.")
        return

    # Category-wise expense chart
    st.subheader("Category-wise Expenses")

    category_data = (
        df.groupby("Category")["Amount"]
        .sum()
        .reset_index()
    )

    fig1 = px.pie(
        category_data,
        names="Category",
        values="Amount",
        title="Expenses by Category",
        hole=0.4
    )

    st.plotly_chart(
        fig1,
        width="stretch",
        key="category_pie_chart"
    )

    # Monthly expense chart
    st.subheader("Monthly Expenses")

    monthly_df = df.copy()
    monthly_df["Date"] = pd.to_datetime(
        monthly_df["Date"]
    )

    monthly_df["Month"] = (
        monthly_df["Date"].dt.strftime("%Y-%m")
    )

    monthly_data = (
        monthly_df.groupby("Month")["Amount"]
        .sum()
        .reset_index()
    )

    fig2 = px.bar(
        monthly_data,
        x="Month",
        y="Amount",
        title="Monthly Expense Report",
        text_auto=True
    )

    st.plotly_chart(
        fig2,
        width="stretch",
        key="monthly_expense_chart"
    )
