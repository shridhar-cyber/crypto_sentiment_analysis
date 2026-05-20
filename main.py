from analysis import run_analysis
from visualization import create_visuals

def main():
    print("\nStarting Crypto Sentiment Trading Analysis...\n")

    merged_df, summary = run_analysis()

    print("\nKey Summary:")
    print(summary)

    create_visuals(merged_df)

    print("\nDone! Check the 'outputs' folder for graphs.\n")


if __name__ == "__main__":
    main()