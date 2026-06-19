# inspect_dataset.py

import pandas as pd

df = pd.read_csv("data/phishing_urls_v2.csv")

print(df["result"].value_counts())

print("\nLabel counts:")
print(df["label"].value_counts())

print("\nCross check:")
print(pd.crosstab(df["label"], df["result"]))