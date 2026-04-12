import pandas as pd
import numpy as np

df = pd.read_csv("benhnhan.csv")

df["GioiTinh"] = df["GioiTinh"].replace({"M":"Nam","F":"Nữ","Male":"Nam"})

df.fillna(df.median(numeric_only=True), inplace=True)

num_cols = ["Tuoi","HuyetApTamThu","HuyetApTamTruong","DuongHuyet"]

Q1 = df[num_cols].quantile(0.25)
Q3 = df[num_cols].quantile(0.75)
IQR = Q3 - Q1

df = df[~((df[num_cols] < (Q1 - 1.5*IQR)) | (df[num_cols] > (Q3 + 1.5*IQR))).any(axis=1)]

df["ChanDoan"] = df["ChanDoan"].map({"A":0,"B":1,"C":2})

from sklearn.preprocessing import MinMaxScaler
scaler = MinMaxScaler()

df[num_cols] = scaler.fit_transform(df[num_cols])

df.to_csv("benhnhan_clean.csv", index=False)