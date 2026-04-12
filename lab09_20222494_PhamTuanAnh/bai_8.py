import pandas as pd
import sys
sys.stdout.reconfigure(encoding='utf-8')

df8 = pd.read_csv('chitieu.csv')

df8 = df8[df8['SoTien'] > 0]

bins = [0, 200000, 1000000, float('inf')]
labels = ['Thấp', 'Trung bình', 'Cao']
df8['MucChiTieu'] = pd.cut(df8['SoTien'], bins=bins, labels=labels)

thong_ke_muc = df8['MucChiTieu'].value_counts()

tong_theo_nhom = df8.groupby('NhomChiTieu')['SoTien'].agg(['sum', 'count'])

print(df8)
print("\nThống kê theo mức chi tiêu:")
print(thong_ke_muc)
print("\nTổng chi tiêu theo nhóm:")
print(tong_theo_nhom)