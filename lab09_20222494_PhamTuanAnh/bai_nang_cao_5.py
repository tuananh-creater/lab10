import pandas as pd
import numpy as np

df = pd.read_csv("data.csv")

df_raw = df.copy()

df = df.drop_duplicates()

df["Ten"] = df["Ten"].str.strip()

df["Ngay"] = pd.to_datetime(df["Ngay"], errors="coerce")

df["Gia"] = df["Gia"].astype(str).str.replace(r"[^\d-]","",regex=True).astype(int)

df = df[df["Gia"] > 0]

Q1 = df["Gia"].quantile(0.25)
Q3 = df["Gia"].quantile(0.75)
IQR = Q3 - Q1

df = df[(df["Gia"] >= Q1 - 1.5*IQR) & (df["Gia"] <= Q3 + 1.5*IQR)]

df["Thang"] = df["Ngay"].dt.month
df["GiaLog"] = np.log(df["Gia"])
df["Nhom"] = pd.cut(df["Gia"], bins=3)

df_raw.to_csv("raw.csv", index=False)
df.to_csv("clean.csv", index=False)