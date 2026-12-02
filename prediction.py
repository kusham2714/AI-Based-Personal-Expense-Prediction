
import pandas as pd
from sklearn.linear_model import LinearRegression


def predict_expenses(df):

    if len(df) < 2:
        return None

    # Convert dates into datetime
    data = df.copy()
    data["Date"] = pd.to_datetime(data["Date"])

    # Group expenses month-wise
    monthly_data = (
        data.groupby(data["Date"].dt.to_period("M"))["Amount"]
        .sum()
        .reset_index()
    )

    if len(monthly_data) < 2:
        return None

    # Prepare training data
    monthly_data["Month_Number"] = range(len(monthly_data))

    X = monthly_data[["Month_Number"]]
    y = monthly_data["Amount"]

    # Train Machine Learning model
    model = LinearRegression()
    model.fit(X, y)

    # Predict next month's expense
    next_month = [[len(monthly_data)]]
    prediction = model.predict(next_month)[0]

    return max(0, prediction)
