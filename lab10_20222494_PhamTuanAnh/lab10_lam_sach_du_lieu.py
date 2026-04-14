import pandas as pd
import numpy as np
import sys
sys.stdout.reconfigure(encoding='utf-8')

# Bài 1: Đọc dữ liệu
df = pd.read_csv("student_performance_dirty.csv")

print(df.head())
print(df.info())
print(df.isna().sum())


# Bài 2: Chuẩn hóa class_name và gender
df["class_name"] = (df["class_name"]
                   .str.replace("-", " ")
                   .str.replace(r"\s+", " ", regex=True)
                   .str.strip()
                   .str.upper()
                   .replace({"CNTT1": "CNTT 1",
                             "CNTT2": "CNTT 2",
                             "CNTT3": "CNTT 3"}))

df["gender"] = (df["gender"]
                .astype("string")
                .str.strip()
                .str.lower()
                .replace({"nam": "Nam", "nữ": "Nữ", "nu": "Nữ"}))


# Bài 3: Xử lý missing
df["gender"] = df["gender"].fillna("Không rõ")
df["attendance_rate"] = df["attendance_rate"].fillna(df["attendance_rate"].median())
df["phone"] = df["phone"].fillna("Chưa cập nhật")


# Bài 4: Xóa trùng
print("Trùng toàn bộ:", df.duplicated().sum())
print("Trùng ID:", df.duplicated(subset=["student_id"]).sum())

df = df.drop_duplicates()
df = df.drop_duplicates(subset=["student_id"], keep="first")


# Bài 5: Xử lý điểm sai
invalid = ~df["score_python"].between(0, 10)
print(df.loc[invalid, ["student_id", "score_python"]])

df.loc[invalid, "score_python"] = np.nan
df["score_python"] = df["score_python"].fillna(df["score_python"].median())


# Bài 6: Chuẩn hóa chuỗi
df["full_name"] = (df["full_name"]
                  .str.replace(r"\s+", " ", regex=True)
                  .str.strip()
                  .str.title())

email_mask = df["email"].str.contains(r"^[\w\.-]+@[\w\.-]+\.\w+$", regex=True, na=False)
print("Email sai:")
print(df.loc[~email_mask, ["student_id", "email"]])

df["phone"] = df["phone"].astype("string").str.replace(r"\D", "", regex=True)


# Bài 7: Chuyển ngày
df["birth_date"] = pd.to_datetime(df["birth_date"], errors="coerce", dayfirst=True)
print("Ngày lỗi:", df["birth_date"].isna().sum())


# Bài 8: Phân loại điểm
bins = [0, 5, 6.5, 8, 10]
labels = ["Yếu", "Trung bình", "Khá", "Giỏi"]

df["level"] = pd.cut(df["score_python"], bins=bins, labels=labels, include_lowest=True)


# Bài 9: Outlier attendance
q1 = df["attendance_rate"].quantile(0.25)
q3 = df["attendance_rate"].quantile(0.75)
iqr = q3 - q1

lower = q1 - 1.5 * iqr
upper = q3 + 1.5 * iqr

outlier = df[(df["attendance_rate"] < lower) | (df["attendance_rate"] > upper)]
print("Outlier:")
print(outlier[["student_id", "attendance_rate"]])


# Bài 10: Lưu file sạch
df.to_csv("student_performance_clean.csv", index=False, encoding="utf-8-sig")
print("Đã lưu file sạch")