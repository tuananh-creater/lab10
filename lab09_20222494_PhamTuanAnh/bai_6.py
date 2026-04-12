import pandas as pd

data = {
    "Gia":["1,000đ","2,500đ"],
    "DanhMuc":["DIEN TU","Thoi trang"],
    "SoLuongTon":[10,-5]
}

df = pd.DataFrame(data)

df["Gia"] = df["Gia"].str.replace(r"[^\d]", "", regex=True).astype(int)
df["DanhMuc"] = df["DanhMuc"].str.lower()

df = df[df["SoLuongTon"] >= 0]

df = df.sort_values(by="Gia", ascending=False)

print(df)