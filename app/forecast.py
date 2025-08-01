# app/forecast.py
import pandas as pd
import matplotlib.pyplot as plt
from statsmodels.tsa.arima.model import ARIMA
import os

def generate_forecasts(df_dict):
    os.makedirs("app/static/plots", exist_ok=True)
    os.makedirs("app/static/tables", exist_ok=True)

    results = []

    for company, df in df_dict.items():
        if not {'Date', 'Close'}.issubset(df.columns):
            continue
        df = df[['Date', 'Close']].dropna()
        df['Date'] = pd.to_datetime(df['Date'])
        df.set_index('Date', inplace=True)

        if len(df) < 10:
            continue

        model = ARIMA(df['Close'], order=(5,1,0)).fit()
        forecast = model.forecast(steps=1).iloc[0]

        # Plot
        plt.figure(figsize=(6,4))
        df['Close'].plot(label="Historical")
        plt.plot(df.index[-1] + pd.Timedelta(days=1), forecast, 'ro', label="Forecast")
        plt.legend()
        plt.title(f"{company} Forecast")
        plot_fp = f"app/static/plots/{company}_forecast.png"
        plt.savefig(plot_fp)
        plt.close()

        # Table
        tab = pd.DataFrame({
            "Company": [company],
            "Date": [df.index[-1].date()],
            "Forecast_Close": [forecast]
        })
        tab_fp = f"app/static/tables/{company}_forecast.csv"
        tab.to_csv(tab_fp, index=False)

        results.append({
            "company": company,
            "plot": f"/static/plots/{company}_forecast.png",
            "table": f"/static/tables/{company}_forecast.csv",
            "forecast": float(forecast)
        })

    return results




