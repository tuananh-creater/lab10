import pandas as pd
import numpy as np

df1 = pd.read_csv('diem_sinhvien.csv')

print(df1.isna().sum())

df1['DiemQT'] = df1['DiemQT'].fillna(df1['DiemQT'].mean())
df1['DiemThi'] = df1['DiemThi'].fillna(df1['DiemThi'].mean())

df1['HoTen'] = df1['HoTen'].fillna("ChuaCapNhat")

df1['DiemTK'] = 0.4 * df1['DiemQT'] + 0.6 * df1['DiemThi']

def phan_loai(diem):
    if diem >= 8.5: return 'A'
    elif diem >= 7.0: return 'B'
    elif diem >= 5.5: return 'C'
    else: return 'D'

df1['XepLoai'] = df1['DiemTK'].apply(phan_loai)

print(df1)