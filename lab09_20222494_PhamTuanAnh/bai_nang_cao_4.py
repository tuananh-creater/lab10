import pandas as pd
import numpy as np

df = pd.read_csv("reviews.csv")

df = df.drop_duplicates()

df["Rating"] = df["Rating"].apply(lambda x: x if 1 <= x <= 5 else np.nan)

df["Comment"] = df["Comment"].str.strip().str.replace(r"(.)\1+","\1",regex=True)

df["DoDai"] = df["Comment"].str.len()

df["ProductCategory"] = df["ProductCategory"].str.lower()

avg = df.groupby("ProductCategory")["Rating"].mean()