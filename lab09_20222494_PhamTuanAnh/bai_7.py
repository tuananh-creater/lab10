import pandas as pd
import sys
sys.stdout.reconfigure(encoding='utf-8')

df7 = pd.read_csv('khaosat.csv')

mapping = {
    'Yes': 1, 'Y': 1, 'y': 1, 'Có': 1, 'có': 1,
    'No': 0, 'N': 0, 'n': 0, 'Không': 0, 'không': 0
}
df7['CoLamThem'] = df7['CoLamThem'].map(mapping)

df7 = df7.rename(columns={
    'MaSV': 'ma_sv',
    'GioHocMoiNgay': 'gio_hoc',
    'MucDoHaiLong': 'muc_do_hl',
    'CoLamThem': 'lam_them'
})

df7 = df7[df7['gio_hoc'] >= 0]

counts = df7['lam_them'].value_counts()

print(df7)
print("\nThống kê làm thêm (1: Có, 0: Không):")
print(counts)