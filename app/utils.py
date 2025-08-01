import pandas as pd
import matplotlib.pyplot as plt
from statsmodels.tsa.arima.model import ARIMA
import os

def process_sheet(company, df, output_dir):
    df['Date'] = pd.to_datetime(df['Date'])
    df.set_index('Date', inplace=True)
    df = df.sort_index()
    df = df.asfreq('D').fillna(method='ffill')

    model = ARIMA(df['Close'], order=(5, 1, 0))
    model_fit = model.fit()
    forecast = model_fit.forecast(steps=1)

    forecast_date = df.index[-1] + pd.Timedelta(days=1)
    forecast_value = forecast.iloc[0]

    # Save plot
    fig, ax = plt.subplots(figsize=(10, 4))
    df['Close'].plot(ax=ax, label='Historical')
    ax.axvline(df.index[-1], color='gray', linestyle='--')
    ax.plot(forecast_date, forecast_value, 'ro', label='Forecast')
    ax.legend()
    ax.set_title(f"{company} Forecast")
    plot_path = os.path.join(output_dir, f"{company}_forecast.png")
    fig.savefig(plot_path)
    plt.close()

    # Save table as CSV
    table_data = pd.DataFrame({
        "Date": [forecast_date.strftime('%Y-%m-%d')],
        "Forecast": [forecast_value]
    })
    table_path = os.path.join(output_dir, f"{company}_forecast.csv")
    table_data.to_csv(table_path, index=False)

    return {
        "company": company,
        "plot_url": f"/output/{company}_forecast.png",
        "table": table_data.to_dict(orient="records")
    }

