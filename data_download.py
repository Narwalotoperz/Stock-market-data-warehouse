import yfinance as yf
from time import sleep
from datetime import datetime, timedelta
import pandas as pd
import numpy as np
from sqlalchemy import create_engine

tickers = pd.read_csv("Tickers_List_Final.csv")
tickers_list = tickers['SYMBOL'].to_list()

yesterday = datetime.now() - timedelta(days=1)
today = datetime.now()
start_date = yesterday.strftime('%Y-%m-%d')
end_date = today.strftime('%Y-%m-%d')

def fetch_market_data(tickers_list, start_date, end_date, delay=1, save_path="partial_market_data.csv"):
    all_data = []
    missing_tickers = []
    for idx, ticker in enumerate(tickers_list):
        print(f"[{idx+1}/{len(tickers_list)}] Pobieranie danych dla {ticker}...")
        try:
            ticker_data = yf.Ticker(ticker).history(start=start_date, end=end_date)
            if not ticker_data.empty:
                ticker_data.reset_index(inplace=True)
                ticker_data["Ticker"] = ticker
                all_data.append(ticker_data)

                pd.DataFrame(ticker_data).to_csv(save_path, mode='a', index=False, header=not pd.io.common.file_exists(save_path))
                
            else:
                print(f"Brak danych dla {ticker}")
                missing_tickers.append(ticker)
        except Exception as e:
            print(f"Błąd podczas pobierania danych dla {ticker}: {e}")
            missing_tickers.append(ticker)
        sleep(delay)
    
    print("✅ Pobieranie zakończone.")
    print(f"Brak danych dla {len(missing_tickers)} spółek: {missing_tickers}")
    return pd.concat(all_data, axis=0) if all_data else pd.DataFrame()

market_data = fetch_market_data(tickers_list, start_date, end_date, delay=1)
market_data = market_data[["Date", "Ticker", "Open", "High", "Low", "Close", "Volume"]]
market_data_copy = market_data

#adding new dates to the date table
date_list = pd.date_range(start=start_date, end=end_date).to_list()


date_dim = pd.DataFrame({"Date": [d.strftime('%Y-%m-%d') for d in date_list], 
                         "Year" : [d.year for d in date_list],
                         "Month": [d.month for d in date_list],
                         "Day": [d.day for d in date_list],
                         "Week": [d.week for d in date_list],
                         "Quater": [d.quarter for d in date_list],
                         "Weekday": [d.weekday() for d in date_list]})

for i, day in enumerate(date_dim["Weekday"]):
    if day >= 5:
        date_dim.loc[i, "Is_Weekend"] = True
    else:
        date_dim.loc[i, "Is_Weekend"] = False


# Connection to Snowflake
user = 'FINANCE_USER'
password = 'magiserka_wh'
account = 'tb99443.europe-west3.gcp'
warehouse = 'FINANCE_WAREHOUSE'
database = 'FINANCE_DATABASE'
schema = 'PUBLIC'
role = 'FINANCE_ROLE'

engine = create_engine(
    f'snowflake://{user}:{password}@{account}/{database}/{schema}?warehouse={warehouse}&role={role}'
)

date_column_maping = {
    'Date': "`DATE`" ,
    'Year': "`YEAR`",
    'Month': "`MONTH`",
    'Day': "`DAY`",
    'Week': "`WEEK`",
    'Quater': "`QUARTER`",
    'Is_Weekend': 'IS_WEEKEND'    
}

# Map columns
date_dim = date_dim.rename(columns=date_column_maping)

# Make sure only required columns are uploaded
date_dim = date_dim[list(date_column_maping.values())]

# Clear data
date_dim.replace([np.inf, -np.inf], np.nan, inplace=True)
date_dim.dropna(how='all', inplace=True)

# Send data to Snowflake in chunks of 15000 rows
date_dim.to_sql(
    name='dates_dim',
    con=engine,
    schema=schema,
    if_exists='append',  # or 'replace' if you want to overwrite
    index=False,
    chunksize=15000
)

#connecting to the database and fetching data for ticker_dim to assign the appropriate ticker_id

import snowflake.connector
import pandas as pd

conn = snowflake.connector.connect(
    user = 'FINANCE_USER',
    password = 'magiserka_wh',
    account = 'tb99443.europe-west3.gcp',
    warehouse = 'FINANCE_WAREHOUSE',
    database = 'FINANCE_DATABASE',
    schema = 'PUBLIC',
    role = 'FINANCE_ROLE'
)

ticker_dim = pd.read_sql("select distinct ticker_id, symbol from ticker_dim order by ticker_id", conn)

market_data = market_data.set_index("Ticker").join(ticker_dim.set_index("SYMBOL")).reset_index()

# Sort input data (important for rolling/EMA calculations)
market_data = market_data.sort_values(by=['TICKER_ID', 'Date'])

# Calculate EMA_12 and EMA_26 grouped by Ticker
market_data['EMA_12'] = market_data.groupby('Ticker')['Close'].transform(lambda x: x.ewm(span=12, adjust=False).mean())
market_data['EMA_26'] = market_data.groupby('Ticker')['Close'].transform(lambda x: x.ewm(span=26, adjust=False).mean())

# MACD = EMA_12 - EMA_26
market_data['MACD'] = market_data['EMA_12'] - market_data['EMA_26']

# Signal Line = 9-period SMA of MACD
market_data['Signal_Line'] = market_data.groupby('Ticker')['MACD'].transform(lambda x: x.rolling(window=9).mean())

# Histogram = MACD - Signal Line
market_data['Histogram'] = market_data['MACD'] - market_data['Signal_Line']

market_data["Date"] = market_data['Date'].apply(lambda x: x.date())

import numpy as np

# === MAPPING KOLUMN ===
column_mapping_market = {
    'Date': 'DATE',
    'TICKER_ID': "TICKER_ID",
    'Open': 'OPEN',
    'High': 'HIGH',
    'Low': 'LOW',
    'Close': 'CLOSE',
    'Volume': 'VOLUME',
    'EMA_12': 'EMA_12',
    'EMA_26': 'EMA_26',
    'MACD': 'MACD',
    'Signal_Line': "SIGNAL_LINE",
    'Histogram': 'HISTOGRAM'
    
}

market_data = market_data.rename(columns=column_mapping_market)

market_data = market_data[list(column_mapping_market.values())]

market_data.replace([np.inf, -np.inf], np.nan, inplace=True)
market_data.dropna(how='all', inplace=True)

# Send data to Snowflake in chunks of 15000 rows
market_data.to_sql(
    name='TICKER_FACT',
    con=engine,
    schema=schema,
    if_exists='append',  
    index=False,
    chunksize=15000
)
