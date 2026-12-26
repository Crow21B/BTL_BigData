from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.model_selection import GroupShuffleSplit

# Đường dẫn tương đối theo vị trí file .py
ROOT = Path(__file__).resolve().parent.parent
IN_PATH = ROOT / "outputs" / "data_features.csv"
OUT_DIR = ROOT / "outputs"
OUT_DIR.mkdir(parents=True, exist_ok=True)
OUT_PATH = OUT_DIR / "data_split.csv"

LEVELS = ["Thấp", "Trung bình", "Cao"]
RANDOM_STATE = 42

# 1. Đọc dữ liệu đặc trưng từ bước 2
df = pd.read_csv(IN_PATH)

# 2. Chia train/test theo nhóm cấp phối mix_id để tránh rò rỉ dữ liệu
splitter = GroupShuffleSplit(n_splits=1, test_size=0.2, random_state=RANDOM_STATE)
train_idx, test_idx = next(splitter.split(df, groups=df["mix_id"]))

df["split"] = ""
df.iloc[train_idx, df.columns.get_loc("split")] = "train"
df.iloc[test_idx, df.columns.get_loc("split")] = "test"

train_mix = set(df.loc[df["split"] == "train", "mix_id"])
test_mix = set(df.loc[df["split"] == "test", "mix_id"])
assert train_mix.isdisjoint(test_mix), "Có mix_id nằm ở cả train và test!"
assert (df["split"] != "").all(), "Còn dòng chưa được gán split!"

# 3. Tính ngưỡng phân vị 1/3 và 2/3 của strength trên tập train rồi áp dụng cho cả hai tập
train_mask = df["split"] == "train"
q1, q2 = df.loc[train_mask, "strength"].quantile([1 / 3, 2 / 3])

s = df["strength"]
df["strength_level"] = np.select(
    [s <= q1, s <= q2, s > q2], LEVELS, default=None
)
assert df["strength_level"].notna().all(), "Có dòng không gán được strength_level!"

# 4. In thống kê
print(f"Ngưỡng trên tập train: q1 = {q1:.4f} MPa, q2 = {q2:.4f} MPa")
for name in ("train", "test"):
    sub = df[df["split"] == name]
    counts = sub["strength_level"].value_counts().reindex(LEVELS, fill_value=0)
    ratios = counts / len(sub) * 100
    print(f"\n--- Tập {name} ---")
    print(f"Số dòng: {len(sub)} ({len(sub) / len(df) * 100:.2f}%)")
    print(f"Số cấp phối (mix_id): {sub['mix_id'].nunique()}")
    print("Tỷ lệ 3 lớp strength_level:")
    for lvl in LEVELS:
        print(f"  {lvl}: {counts[lvl]} ({ratios[lvl]:.2f}%)")

# 5. Lưu kết quả, giữ nguyên mọi cột gốc và thêm split, strength_level
df.to_csv(OUT_PATH, index=False, encoding="utf-8-sig")
print(f"\nĐã lưu {OUT_PATH.relative_to(ROOT)}")
