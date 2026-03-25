import pandas as pd
from prophet import Prophet
from .models import SalesData


def generate_forecast(days=7):
    """
    Generate demand forecast for next 'days'
    """

    # 🔹 Fetch data from DB
    data = SalesData.objects.all().values(
        'date', 'daily_sales', 'season'
    )

    df = pd.DataFrame(data)

    # ❗ Safety check
    if df.empty or len(df) < 2:
        return []

    # 🔹 Group by date
    df = df.groupby('date').agg({
        'daily_sales': 'sum',
        'season': 'first'
    }).reset_index()

    # 🔹 Rename for Prophet
    df.rename(columns={
        'date': 'ds',
        'daily_sales': 'y'
    }, inplace=True)

    # 🔹 Convert season to numeric
    df['season'] = df['season'].astype('category').cat.codes

    # 🔹 Create model
    model = Prophet()
    model.add_regressor('season')

    # 🔹 Train model
    model.fit(df)

    # 🔹 Create future dataframe
    future = model.make_future_dataframe(periods=days)

    # Use last known season
    future['season'] = df['season'].iloc[-1]

    # 🔹 Predict
    forecast = model.predict(future)

    # 🔹 Clean & rename output
    forecast['date'] = forecast['ds'].dt.date
    forecast['predicted_sales'] = forecast['yhat'].round(2)
    forecast['min_expected_sales'] = forecast['yhat_lower'].round(2)
    forecast['max_expected_sales'] = forecast['yhat_upper'].round(2)

    # 🔹 Return clean readable output
    return forecast[
        ['date', 'predicted_sales', 'min_expected_sales', 'max_expected_sales']
    ]