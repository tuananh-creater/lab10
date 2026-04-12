import pandas as pd
import sys
sys.stdout.reconfigure(encoding='utf-8')

df10 = pd.read_csv('lienhe.csv', dtype={'SoDienThoai': str})

df10['Email'] = df10['Email'].str.lower()

email_regex = r'^[a-z0-9._%+-]+@[a-z0-9.-]+\.[a-z]{2,}$'
df10['Email_HopLe'] = df10['Email'].str.contains(email_regex)

df10['MaVung_DauSo'] = df10['SoDienThoai'].str.extract(r'(^0\d{1,3}|^84)')

df10['DiaChi'] = df10['DiaChi'].str.strip()

df10['Domain'] = df10['Email'].str.extract(r'@(.+)$')

print(df10[['HoTen', 'Email', 'Email_HopLe', 'MaVung_DauSo', 'Domain', 'DiaChi']])