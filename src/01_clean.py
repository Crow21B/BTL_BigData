from pathlib import Path
import pandas as pd

# Đường dẫn tương đối theo vị trí file .py
ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "data" / "Concrete_Data.xls"
OUT_DIR = ROOT / "outputs"
FIG_DIR = ROOT / "figures"
OUT_DIR.mkdir(parents=True, exist_ok=True)
FIG_DIR.mkdir(parents=True, exist_ok=True)

COLS = [
    "cement", "slag", "fly_ash", "water", "superplasticizer",
    "coarse_agg", "fine_agg", "age", "strength",
]
COMP_COLS, FEATURE_COLS = COLS[:7], COLS[:8]

# 1. Đọc dữ liệu gốc và đổi tên cột
df = pd.read_excel(DATA_PATH)
assert len(df.columns) == len(COLS), f"Kỳ vọng {len(COLS)} cột, thực tế {len(df.columns)}"
df.columns = COLS

# 2. Thống kê tổng quan từng cột (dữ liệu gốc)
raw_zero = df[COMP_COLS].eq(0)
summary = pd.DataFrame({
    "column": COLS,
    "dtype": df.dtypes.astype(str).values,
    "missing": df.isna().sum().values,
    "min": df.min().values,
    "max": df.max().values,
    "median": df.median().values,
    "zero_count": raw_zero.sum().reindex(COLS).astype("Int64").values,
    "zero_pct": (raw_zero.mean() * 100).round(2).reindex(COLS).values,
})
print(f"Kích thước ban đầu: {df.shape[0]} dòng x {df.shape[1]} cột")
print("\n--- Kiểm tra từng cột (dữ liệu gốc) ---")
print(summary.to_string(index=False))

# 3. Loại trùng hoàn toàn trên 9 cột; giữ mẫu lặp (trùng 7 thành phần + age, khác strength)
df_clean = df.drop_duplicates(keep="first").reset_index(drop=True)
n_exact_dup = len(df) - len(df_clean)
rep_mask = df_clean.duplicated(subset=FEATURE_COLS, keep=False)
n_rep_groups = df_clean.loc[rep_mask].groupby(FEATURE_COLS).ngroups

print(f"\nSố dòng trùng hoàn toàn (9 cột) đã loại: {n_exact_dup}")
print(f"Kích thước sau khi loại trùng: {df_clean.shape[0]} dòng x {df_clean.shape[1]} cột")
print(
    f"Mẫu lặp (cùng 7 thành phần + age, khác strength, được giữ lại): "
    f"{int(rep_mask.sum())} dòng ({n_rep_groups} nhóm)"
)

# 4. Số lượng và tỷ lệ giá trị 0 của từng thành phần (dữ liệu sạch)
clean_zero = df_clean[COMP_COLS].eq(0)
zeros_clean = pd.DataFrame({
    "component": COMP_COLS,
    "zero_count": clean_zero.sum().values,
    "zero_pct": (clean_zero.mean() * 100).round(2).values,
})
print("\n--- Giá trị 0 của từng thành phần (dữ liệu sạch) ---")
print(zeros_clean.to_string(index=False))

# 5. Số mẫu theo từng giá trị tuổi (dữ liệu sạch)
print("\n--- Số mẫu theo từng giá trị tuổi (dữ liệu sạch) ---")
print(df_clean["age"].value_counts().sort_index().to_string())

# 6. Lưu kết quả CSV với encoding utf-8-sig
df_clean.to_csv(OUT_DIR / "data_clean.csv", index=False, encoding="utf-8-sig")
summary.to_csv(OUT_DIR / "kiem_tra_du_lieu.csv", index=False, encoding="utf-8-sig")
assert not df_clean.duplicated().any()
print("\nĐã lưu outputs/data_clean.csv và outputs/kiem_tra_du_lieu.csv")