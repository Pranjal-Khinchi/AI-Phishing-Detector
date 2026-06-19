import pandas as pd

df = pd.read_csv("data/phishing_urls_v2.csv")

for site in ["google.com", "github.com", "youtube.com"]:
    matches = df[df["url"].str.contains(site, case=False, na=False)]
    print("\n", site)
    print(matches[["url","label","result"]].head(20))