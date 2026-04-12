import pandas as pd
import numpy as np

df1 = pd.read_csv("banhang_thang1.csv")
df2 = pd.read_csv("banhang_thang2.csv")
df3 = pd.read_csv("banhang_thang3.csv")

df = pd.concat([df1,df2,df3], ignore_index=True)

df.columns = ["MaDon","NgayDat","Tien","SanPham"]

df = df.drop_duplicates(subset=["MaDon"])

df["NgayDat"] = pd.to_datetime(df["NgayDat"], errors="coerce")

df["Tien"] = df["Tien"].astype(str).str.replace(r"[^\d]","",regex=True).astype(int)

df["Thang"] = df["NgayDat"].dt.month

doanhthu = df.groupby("Thang")["Tien"].sum()
top5 = df.groupby("SanPham")["Tien"].sum().nlargest(5)
loi = df.isna().sum()