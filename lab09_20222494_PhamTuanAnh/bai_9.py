import pandas as pd
import matplotlib.pyplot as plt
import sys
sys.stdout.reconfigure(encoding='utf-8')

df9 = pd.read_csv('moitruong.csv')
df9['NhietDo'] = df9['NhietDo'].astype(float)

Q1 = df9['NhietDo'].quantile(0.25)
Q3 = df9['NhietDo'].quantile(0.75)
IQR = Q3 - Q1
lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR

df9['Outlier'] = (df9['NhietDo'] < lower_bound) | (df9['NhietDo'] > upper_bound)

print("Thống kê trước khi xử lý:")
print(df9['NhietDo'].describe())

median_val = df9['NhietDo'].median()
df9.loc[df9['Outlier'], 'NhietDo'] = median_val

print("\nThống kê sau khi xử lý:")
print(df9['NhietDo'].describe())

df9.boxplot(column=['NhietDo'])
plt.title('Biểu đồ hộp Nhiệt độ sau xử lý')
plt.show()