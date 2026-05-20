import pandas as pd
import numpy as np

def run_analysis():

    trader_df = pd.read_csv("data/historical_data.csv")
    sentiment_df = pd.read_csv("data/fear_greed.csv")

    # CLEAN COLUMN NAMES
    trader_df.columns = trader_df.columns.str.strip().str.lower().str.replace(" ", "_")
    sentiment_df.columns = sentiment_df.columns.str.strip().str.lower().str.replace(" ", "_")

    print("\nTrader Columns:", trader_df.columns)
    print("\nSentiment Columns:", sentiment_df.columns)

    # ----------------------------
    # FIX TIMESTAMP PROPERLY (KEY FIX)
    # ----------------------------

    # Convert to numeric first (detect unix)
    trader_ts = pd.to_numeric(trader_df['timestamp'], errors='coerce')

    # If values are large → milliseconds
    if trader_ts.dropna().median() > 1e12:
        trader_df['timestamp'] = pd.to_datetime(trader_ts, unit='ms', errors='coerce')
    else:
        trader_df['timestamp'] = pd.to_datetime(trader_ts, unit='s', errors='coerce')

    # Drop bad timestamps
    trader_df = trader_df.dropna(subset=['timestamp'])

    # Sentiment date fix
    sentiment_df['date'] = pd.to_datetime(sentiment_df['date'], errors='coerce')

    # Create unified date
    trader_df['date'] = trader_df['timestamp'].dt.date
    sentiment_df['date'] = sentiment_df['date'].dt.date

    # DEBUG
    print("\nTrader Date Range:", trader_df['date'].min(), "→", trader_df['date'].max())
    print("Sentiment Date Range:", sentiment_df['date'].min(), "→", sentiment_df['date'].max())

    # MERGE
    merged_df = pd.merge(trader_df, sentiment_df, on="date", how="inner")

    print("\nMerged Rows:", len(merged_df))

    # CLEAN PNL
    merged_df['closed_pnl'] = pd.to_numeric(merged_df['closed_pnl'], errors='coerce')
    merged_df = merged_df.dropna(subset=['closed_pnl'])

    summary = merged_df.groupby("classification")["closed_pnl"].mean()

    return merged_df, summary