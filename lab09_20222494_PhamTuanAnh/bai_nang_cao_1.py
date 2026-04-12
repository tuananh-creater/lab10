import pandas as pd
import numpy as np

df = pd.read_csv("tuyensinh.csv")

df["HoTen"] = df["HoTen"].fillna("ChuaCapNhat").str.strip().str.title()

df["GioiTinh"] = df["GioiTinh"].replace({
    "male":"Nam","F":"Nữ","Nam":"Nam"
}).fillna("Khac")

df["NgaySinh"] = pd.to_datetime(df["NgaySinh"], errors="coerce")

for col in ["DiemToan","DiemVan","DiemAnh"]:
    df[col] = df[col].apply(lambda x: x if 0 <= x <= 10 else np.nan)

df.fillna(df.mean(numeric_only=True), inplace=True)

df["TongDiem"] = df["DiemToan"] + df["DiemVan"] + df["DiemAnh"]

df["Nhom"] = pd.qcut(df["TongDiem"], q=4, labels=["Yeu","TB","Kha","Gioi"])

df.to_csv("tuyensinh_clean.csv", index=False)

thongke = df.groupby("KhuVuc")["TongDiem"].agg(["mean","count"])
thongke.to_csv("tuyensinh_thongke.csv")