import pandas as pd

def analyze_data(df):
    print("\n📊 BASIC ANALYSIS")
    print("-------------------")
    print("Average Score:", df["score"].mean())
    print("Max Score:", df["score"].max())
    print("Min Score:", df["score"].min())

    print("\nResult Distribution:")
    print(df["result"].value_counts())

    return df