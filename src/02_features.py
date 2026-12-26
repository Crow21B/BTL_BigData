import hashlib
from pathlib import Path
import numpy as np
import pandas as pd

# Đường dẫn tương đối theo vị trí file .py
ROOT = Path(__file__).resolve().parent.parent
IN_PATH = ROOT / "outputs" / "data_clean.csv"
OUT_DIR = ROOT / "outputs"
OUT_DIR.mkdir(parents=True, exist_ok=True)

COMP_COLS = [
    "cement", "slag", "fly_ash", "water",
    "superplasticizer", "coarse_agg", "fine_agg",
]
AGE_LABELS = ["<28 ngày", "28 ngày", ">28 ngày"]
WB_LABELS = ["<0.40", "0.40-0.55", ">0.55"]
MINERAL_LABELS = ["Chỉ xi măng", "Có xỉ", "Có tro bay", "Xỉ và tro bay"]


def make_mix_id(row) -> str:
    # shortcut: làm tròn 6 chữ số thập phân; nâng cấp nếu có dữ liệu khác nhau < 1e-6
    key = "|".join(f"{0.0 if v == 0 else float(v):.6f}" for v in row)
    return "M_" + hashlib.sha256(key.encode("utf-8")).hexdigest()[:10]


# 1. Đọc dữ liệu sạch từ bước 1
df = pd.read_csv(IN_PATH)

# 2. Tạo biến tổng chất kết dính và tỷ lệ nước/chất kết dính (N/CKD)
df["binder"] = df["cement"] + df["slag"] + df["fly_ash"]
df["wb"] = np.where(df["binder"] > 0, df["water"] / df["binder"], np.nan)

# 3. Tạo mã cấp phối mix_id ổn định theo đúng 7 thành phần (không phụ thuộc thứ tự dòng, age, strength)
df["mix_id"] = [make_mix_id(r) for r in df[COMP_COLS].itertuples(index=False, name=None)]
n_unique_mix = df["mix_id"].nunique()
assert n_unique_mix == df.groupby(COMP_COLS, dropna=False).ngroups, "Đụng độ mã mix_id!"

# 4. Phân nhóm tuổi, N/CKD (hai biên 0.40 và 0.55 thuộc nhóm giữa) và phụ gia khoáng
has_slag, has_fly = df["slag"] > 0, df["fly_ash"] > 0
df["age_group"] = np.select(
    [df["age"] < 28, df["age"] == 28, df["age"] > 28], AGE_LABELS, default=None
)
df["wb_group"] = np.select(
    [df["wb"] < 0.40, df["wb"] <= 0.55, df["wb"] > 0.55], WB_LABELS, default=None
)
df["mineral_group"] = np.select(
    [~has_slag & ~has_fly, has_slag & ~has_fly, ~has_slag & has_fly, has_slag & has_fly],
    MINERAL_LABELS,
    default=None,
)

# 5. In thống kê
print(f"Tổng số dòng: {len(df)}")
print(f"Số dòng có binder <= 0 (wb = NaN): {int(df['wb'].isna().sum())}")
print(f"Số cấp phối khác nhau (mix_id): {n_unique_mix}")

group_counts = {}
for col, order in [
    ("age_group", AGE_LABELS),
    ("wb_group", WB_LABELS),
    ("mineral_group", MINERAL_LABELS),
]:
    group_counts[col] = df[col].value_counts(dropna=False).reindex(order, fill_value=0)
    print(f"\n--- Số mẫu theo {col} ---")
    print(group_counts[col].to_string())

print("\n--- Số mẫu theo tổ hợp 3 nhóm (age_group, wb_group, mineral_group) ---")
combo = (
    df.groupby(["age_group", "wb_group", "mineral_group"], dropna=False)
    .size()
    .reset_index(name="n_samples")
)
print(combo.to_string(index=False))

low_combos = combo[combo["n_samples"] < 20]
print(f"\nSố tổ hợp 3 nhóm có < 20 mẫu: {len(low_combos)} / {len(combo)}")
if len(low_combos) > 0:
    print(low_combos.to_string(index=False))

# 6. Phân vị wb và đề xuất ngưỡng thay thế nếu cần
q = df["wb"].quantile([0.0, 0.25, 1 / 3, 0.5, 2 / 3, 0.75, 1.0])
q33, q67 = q[1 / 3], q[2 / 3]
print("\n--- Phân vị của wb ---")
print(
    f"min={q[0.0]:.4f}, Q1={q[0.25]:.4f}, P33={q33:.4f}, median={q[0.5]:.4f}, "
    f"P67={q67:.4f}, Q3={q[0.75]:.4f}, max={q[1.0]:.4f}"
)
msg = (
    "Đề xuất ngưỡng wb_group theo tam phân vị"
    if (group_counts["wb_group"] < 20).any()
    else "Các nhóm đơn wb_group đều >= 20 mẫu. Nếu muốn cân bằng hơn, tham khảo tam phân vị wb"
)
print(f"{msg}: <{q33:.2f}, {q33:.2f}-{q67:.2f}, >{q67:.2f}")

# 7. Kiểm tra nhanh và lưu kết quả
assert df["age_group"].notna().all() and df["mineral_group"].notna().all()
out_path = OUT_DIR / "data_features.csv"
df.to_csv(out_path, index=False, encoding="utf-8-sig")
print(f"\nĐã lưu {out_path.relative_to(ROOT)}")
