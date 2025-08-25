import yfinance as yf
import pandas as pd
import os

DATA_FOLDER = "data"
CSV_FILE = "nifty_indices.csv"

def get_indices_from_csv(csv_file):
    df = pd.read_csv(csv_file)
    return dict(zip(df["Name"], df["Ticker"]))

def download_historic_data(period="2y", indices_to_download=None, csv_file=CSV_FILE):
    indices = get_indices_from_csv(csv_file)
    if indices_to_download is None:
        indices_to_download = list(indices.keys())  # all tickers by default

    os.makedirs(DATA_FOLDER, exist_ok=True)

    for name in indices_to_download:
        symbol = indices[name]
        print(f"Downloading data for {name} ({symbol}) for period {period} ...")
        df = yf.download(symbol, period=period)
        output_path = os.path.join(DATA_FOLDER, f"{name.replace(' ', '_').replace('&', 'and')}_{period}.csv")
        df.to_csv(output_path)

if __name__ == "__main__":
    download_historic_data()
    # Example for specific indices and period:
    # download_historic_data(period="5y", indices_to_download=["Nifty 50", "Nifty IT"])
