import pandas as pd
import sys
sys.stdout.reconfigure(encoding='utf-8')

df5 = pd.read_csv('suckhoe.csv')

tuoi_sai = df5[(df5['Tuoi'] <= 0) | (df5['Tuoi'] > 100)]
print("Dòng có tuổi bất thường:\n", tuoi_sai)

print("\nDữ liệu thiếu:\n", df5[['CanNang', 'ChieuCao']].isna().sum())

df5['CanNang'] = df5['CanNang'].fillna(df5['CanNang'].median())
df5['ChieuCao'] = df5['ChieuCao'].fillna(df5['ChieuCao'].median())

df5['NhomMau'] = df5['NhomMau'].str.upper()

df5['BMI'] = df5['CanNang'] / (df5['ChieuCao'] / 100) ** 2

print("\nKết quả xử lý BMI:")
print(df5)