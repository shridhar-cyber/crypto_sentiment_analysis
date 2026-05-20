import matplotlib.pyplot as plt
import seaborn as sns
import os

def create_visuals(df):

    os.makedirs("outputs", exist_ok=True)

    sns.set_style("darkgrid")

    # Check columns
    print("\nColumns in visualization:", df.columns)

    # 1. PnL by sentiment
    plt.figure(figsize=(7,5))
    sns.barplot(data=df, x="classification", y="closed_pnl")
    plt.title("PnL by Market Sentiment")
    plt.tight_layout()
    plt.savefig("outputs/pnl_by_sentiment.png")
    plt.close()

    # 2. Trade count
    plt.figure(figsize=(7,5))
    sns.countplot(data=df, x="classification")
    plt.title("Trade Count by Sentiment")
    plt.tight_layout()
    plt.savefig("outputs/trade_count.png")
    plt.close()

    print("\nGraphs saved successfully.")