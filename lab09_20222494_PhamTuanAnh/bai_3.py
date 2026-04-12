import pandas as pd
import sys
sys.stdout.reconfigure(encoding='utf-8')

df3 = pd.read_csv('nhansu.csv')

df3['GioiTinh'] = df3['GioiTinh'].replace({'nam': 'Nam', 'nu': 'Nữ', 'Nu': 'Nữ'})

df3['PhongBan'] = df3['PhongBan'].str.title()

df3['HoTen'] = df3['HoTen'].str.strip()

new_columns = {
    'MaNV': 'ma_nv',
    'HoTen': 'ho_ten',
    'GioiTinh': 'gioi_tinh',
    'PhongBan': 'phong_ban',
    'Luong': 'luong'
}
df3 = df3.rename(columns=new_columns)

print(df3)