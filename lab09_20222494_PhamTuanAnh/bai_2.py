import pandas as pd

df2 = pd.read_csv('donhang.csv')

print(df2[df2.duplicated()])

df2 = df2.drop_duplicates(subset=['MaDon'], keep='first')

df2['ThanhTien'] = df2['SoLuong'] * df2['DonGia']

df2['NgayDat'] = pd.to_datetime(df2['NgayDat'])
df2 = df2.sort_values(by='NgayDat', ascending=True)

print(df2)