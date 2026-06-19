import pandas as pd

df = pd.read_csv("data/phishing_urls_v2.csv")

print(df.head())
print()
print(df["result"].value_counts())