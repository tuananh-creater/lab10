import pandas as pd
import sys
sys.stdout.reconfigure(encoding='utf-8')

df4 = pd.read_csv('muonsach.csv')

df4['NgayMuon'] = pd.to_datetime(df4['NgayMuon'])
df4['NgayTra'] = pd.to_datetime(df4['NgayTra'])

df4['TrangThai'] = df4['TrangThai'].str.lower().replace({
    'da tra': 'DaTra', 
    'đã trả': 'DaTra', 
    'chua tra': 'ChuaTra'
})

df4['SoNgayMuon'] = (df4['NgayTra'] - df4['NgayMuon']).dt.days

qua_han = df4[(df4['TrangThai'] == 'ChuaTra') & 
              ((pd.Timestamp.now() - df4['NgayMuon']).dt.days > 30)]

print(df4)
print("\nSinh viên mượn quá 30 ngày chưa trả:")
print(qua_han)