# Đề 25. Ước lượng cường độ chịu nén của bê tông

Bài tập lớn dùng bộ dữ liệu UCI Concrete Compressive Strength. Mục tiêu là phân tích mối liên quan giữa cấp phối, tuổi mẫu và cường độ chịu nén (MPa), rồi đánh giá khả năng dự đoán trên cấp phối chưa xuất hiện trong tập huấn luyện.

## Cấu trúc thư mục

```
BTL_De25/
├── README.md
├── requirements.txt
├── data/
│   └── Concrete_Data.xls        # tải từ UCI, không sửa tay
├── src/
│   ├── 01_clean.py
│   ├── 02_features.py
│   ├── 03_eda.py
│   ├── 04_split.py
│   ├── 05_regression.py
│   ├── 06_classification.py
│   ├── 07_errors.py
│   ├── 08_clustering.py
│   ├── 09_rules.py
│   └── 10_olap.py
├── outputs/                     # CSV và database do code sinh ra
├── figures/                     # biểu đồ PNG
└── docs/
    └── BTL.txt                  # đề bài
```

## Cài đặt và chạy

Nội dung `requirements.txt`:

```
pandas
numpy
matplotlib
scikit-learn
mlxtend
xlrd
```

Lệnh chạy, thực hiện tại thư mục `BTL_DATA/`:

```
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python src/01_clean.py           # chạy lần lượt đến 10_olap.py

cách 2:
Mở terminal tại thư mục gốc dự án /home/crow21b/23/BTL_DATA, sau đó làm theo từng bước:

1. Di chuyển vào thư mục dự án:
cd /home/crow21b/23/BTL_DATA
2. Kích hoạt môi trường Python:
source .venv/bin/activate
3. Kiểm tra môi trường đã kích hoạt:
python --version
4. Chạy script làm sạch:
python -m src.01_clean
```

## Kế hoạch thực hiện

### Giai đoạn 1: Chuẩn bị dữ liệu

| Bước                  | File             | Đầu ra                                   | Xong khi                                              |
| --------------------- | ---------------- | ---------------------------------------- | ----------------------------------------------------- |
| 1. Khảo sát, làm sạch | `01_clean.py`    | `data_clean.csv`, `kiem_tra_du_lieu.csv` | Đã kiểm tra đơn vị, dòng trùng, tuổi, giá trị 0       |
| 2. Tạo biến, nhóm     | `02_features.py` | `data_features.csv`                      | Có `wb`, `mix_id`, nhóm tuổi, nhóm N/CKD, nhóm khoáng |
| 3. Biểu đồ            | `03_eda.py`      | Hình trong `figures/`                    | Ít nhất 5 biểu đồ, mỗi hình có nhận xét               |

N/CKD là tỷ lệ nước trên tổng chất kết dính (xi măng, xỉ, tro bay).

### Giai đoạn 2: Mô hình dự đoán

| Bước                  | File                   | Đầu ra                                                  | Xong khi                                           |
| --------------------- | ---------------------- | ------------------------------------------------------- | -------------------------------------------------- |
| 4. Chia tập, tạo nhãn | `04_split.py`          | `data_split.csv`                                        | Không cấp phối nào nằm ở cả train và test          |
| 5. Hồi quy            | `05_regression.py`     | `pred_regression.csv`, `metrics_regression.csv`         | So sánh trung vị, Linear, Ridge bằng MAE, RMSE, R² |
| 6. Phân lớp           | `06_classification.py` | `pred_classification.csv`, `metrics_classification.csv` | Có 4 độ đo và ma trận nhầm lẫn cho 2 mô hình       |
| 7. Phân tích sai số   | `07_errors.py`         | `errors_*.csv`                                          | Có sai số theo tuổi, N/CKD, nhóm khoáng            |

### Giai đoạn 3: Phân tích mô tả

| Bước            | File               | Đầu ra                                              | Xong khi                                                      |
| --------------- | ------------------ | --------------------------------------------------- | ------------------------------------------------------------- |
| 8. Phân cụm     | `08_clustering.py` | `cluster_*.csv`, hình Elbow, Silhouette, k-distance | Có số cụm, tỷ lệ nhiễu, Silhouette, cường độ theo cụm và tuổi |
| 9. Luật kết hợp | `09_rules.py`      | `rules.csv`, `rules_so_sanh.csv`                    | So sánh Apriori, FP-Growth; chọn tối đa 5 luật                |
| 10. OLAP        | `10_olap.py`       | `concrete_dw.db`, `olap_*.csv`                      | Đủ Roll-up, Drill-down, Slice, Dice, Pivot                    |

Các file CSV và database trong ba bảng trên nằm ở `outputs/`.

## Chia việc

Hai người làm chung phần code. Báo cáo mỗi người tự viết.

| Người | File code                          | Số phần |
| ----- | ---------------------------------- | ------- |
| A     | `01`, `02`, `04`, `05`, `06`, `07` | 6       |
| B     | `03`, `08`, `09`, `10`             | 4       |

Thứ tự làm và quy ước chung nằm trong `chia_cong_viec.txt`.

## Cách dùng prompt

- Dán PROMPT MỞ ĐẦU trước, sau đó dán lần lượt prompt của từng bước.
- Hai người làm chung phần code, mỗi người tự viết báo cáo. Người A làm bước 1, 2, 4, 5, 6, 7. Người B làm bước 3, 8, 9, 10.
- Mỗi người dùng một cuộc trò chuyện riêng và đều dán PROMPT MỞ ĐẦU trước.
- Người B gửi kèm data_features.csv (bước 3, 8, 10) hoặc data_split.csv (bước 9).
- Mỗi người giữ một cuộc trò chuyện xuyên suốt. Nếu mở cuộc mới, dán lại prompt mở đầu và gửi kèm file kết quả của bước trước.
- Chạy code, rồi gửi lại kết quả (hoặc thông báo lỗi) để được nhận xét trên số liệu thật.
- Chỉ sang bước sau khi mục "Kiểm tra" đã đạt.
- Cần hỏi giảng viên: luật kết hợp có được đưa mức cường độ vào không (file này giả định là có).

Trước khi chạy, tải `Concrete_Data.xls` từ UCI vào `data/`. Đặt đề bài `BTL.txt` vào `docs/`.

### Prompt mở đầu

```text
Bạn hỗ trợ tôi làm bài tập lớn: "Ước lượng cường độ chịu nén của bê tông".
Dữ liệu: UCI Concrete Compressive Strength, file data/Concrete_Data.xls.
Đổi tên cột theo thứ tự: cement, slag, fly_ash, water, superplasticizer, coarse_agg, fine_agg, age, strength.
Đơn vị: thành phần là kg/m3, age là ngày, strength là MPa.
Công cụ: Python, pandas, numpy, matplotlib, scikit-learn, mlxtend.
Quy ước:
- Cấu trúc: data/ (file gốc, không sửa tay), src/ (code), outputs/ (CSV và database), figures/ (PNG).
- Lệnh chạy từ thư mục BTL_DATA/. Trong code dùng pathlib lấy đường dẫn theo vị trí file .py, tự tạo outputs/ và figures/ nếu chưa có.
- Giữ đúng tên file và tên cột trong prompt, vì hai người dùng chung kết quả của nhau.
- N/CKD (biến wb) là tỷ lệ nước trên tổng chất kết dính: xi măng, xỉ, tro bay.
- random_state = 42 ở mọi chỗ có ngẫu nhiên.
- Mỗi bước là một file .py, đọc kết quả bước trước trong outputs/ và ghi kết quả mới vào đó. Hình lưu vào figures/. CSV lưu với encoding utf-8-sig.
- Không dùng strength làm đầu vào cho mô hình hay phân cụm.
- Không tự đặt số liệu. Nhận xét chỉ dựa trên kết quả chạy mà tôi gửi lại.
- Trả lời bằng tiếng Việt, code có chú thích ngắn.
Hãy xác nhận đã hiểu rồi chờ prompt bước 1.
```

### Bước 1. Khảo sát và làm sạch (người A)

```text
Viết 01_clean.py:
1. Đọc data/Concrete_Data.xls và đổi tên cột theo quy ước.
2. In số dòng, số cột, kiểu dữ liệu, số giá trị thiếu, min, max, trung vị từng cột.
3. Đếm và loại dòng trùng hoàn toàn trên cả 9 cột. Đếm riêng các dòng cùng 7 thành phần, cùng tuổi nhưng khác cường độ (mẫu lặp) và giữ lại.
4. Đếm số lượng và tỷ lệ giá trị 0 của từng thành phần.
5. Thống kê số mẫu theo từng giá trị tuổi.
6. Lưu outputs/data_clean.csv và outputs/kiem_tra_du_lieu.csv.
Khi tôi gửi kết quả, viết đoạn nhận xét ngắn về đơn vị, trùng lặp, giá trị 0 và phân bố tuổi.
```

Kiểm tra: file gốc có 1030 dòng. Sau khi loại trùng còn khoảng 1005 dòng.

### Bước 2. Tạo biến và nhóm (người A)

```text
Viết 02_features.py, đọc outputs/data_clean.csv và tạo:
- binder = cement + slag + fly_ash
- wb = water / binder khi binder > 0, ngược lại để NaN
- mix_id: mã theo 7 thành phần (không dùng age và strength), chạy lại phải ra cùng mã
- age_group: "<28 ngày", "28 ngày", ">28 ngày"
- wb_group: "<0.40", "0.40-0.55", ">0.55" (hai biên 0.40 và 0.55 thuộc nhóm giữa)
- mineral_group, xét slag > 0 và fly_ash > 0: "Chỉ xi măng", "Có xỉ", "Có tro bay", "Xỉ và tro bay"
In số cấp phối khác nhau, số mẫu mỗi nhóm và mỗi tổ hợp 3 nhóm. Nếu có nhóm quá ít mẫu, đề xuất ngưỡng khác dựa trên phân vị của wb.
Lưu outputs/data_features.csv.
```

Kiểm tra: số cấp phối khoảng 427.

### Bước 3. Biểu đồ (người B)

```text
Viết 03_eda.py, đọc outputs/data_features.csv và vẽ:
1. Histogram strength
2. Biểu đồ cột số mẫu theo age
3. Scatter cement và strength
4. Scatter water và strength
5. Scatter wb và strength, tô màu theo age_group
6. Boxplot strength theo age_group
Mỗi hình có tiêu đề, tên trục kèm đơn vị, lưu PNG 150 dpi. In thêm tương quan Spearman với strength và trung vị strength theo age_group.
Khi tôi gửi hình và số liệu, viết 2 đến 3 câu nhận xét cho mỗi hình. Chỉ nói về mối liên quan, không kết luận nhân quả.
```

Kiểm tra: đủ ít nhất 5 hình về cường độ, tuổi, nước, xi măng và tỷ lệ wb.

### Bước 4. Chia train/test và tạo nhãn (người A)

```text
Viết 04_split.py, đọc outputs/data_features.csv:
- Chia bằng GroupShuffleSplit(n_splits=1, test_size=0.2, random_state=42), groups = mix_id.
- Dùng assert để chắc chắn không mix_id nào nằm ở cả hai tập.
- Tính q1, q2 là phân vị 1/3 và 2/3 của strength trên train.
- strength_level: "Thấp" (<= q1), "Trung bình" (> q1 và <= q2), "Cao" (> q2). Dùng cùng q1, q2 cho test.
- In q1, q2, số dòng, số cấp phối và tỷ lệ 3 lớp ở mỗi tập.
- Lưu outputs/data_split.csv, giữ mọi cột và thêm split, strength_level.
```

Kiểm tra: không có cấp phối chung giữa train và test. test_size tính theo số nhóm nên tỷ lệ số dòng chỉ gần 80/20.

### Bước 5. Hồi quy (người A)

```text
Viết 05_regression.py, đọc outputs/data_split.csv.
Đầu vào: 7 thành phần và age. Mục tiêu: strength.
Mô hình: DummyRegressor(strategy="median"), LinearRegression, Ridge. Linear và Ridge đặt trong Pipeline với StandardScaler.
Chọn alpha của Ridge bằng GridSearchCV, GroupKFold(5) trên train (groups = mix_id), alpha = np.logspace(-3, 3, 25).
Báo cáo MAE, RMSE, R2 trên test và điểm GroupKFold trên train cho cả 3 mô hình. Vẽ giá trị dự đoán so với thực tế.
Lưu outputs/pred_regression.csv (các dòng test, giữ mọi cột của data_split.csv và thêm pred_median, pred_linear, pred_ridge).
Lưu outputs/metrics_regression.csv (model, cv_mae, cv_rmse, cv_r2, test_mae, test_rmse, test_r2).
```

Kiểm tra: mô hình trung vị có R2 gần 0 hoặc hơi âm. Nếu Linear hay Ridge có R2 trên 0.9 thì tìm lỗi rò rỉ dữ liệu.

### Bước 6. Phân lớp (người A)

```text
Viết 06_classification.py, đọc outputs/data_split.csv.
Đầu vào: 7 thành phần và age, không có strength. Nhãn: strength_level.
So sánh DecisionTreeClassifier và RandomForestClassifier. Chọn tham số bằng GridSearchCV với GroupKFold(5) trên train, scoring = "f1_macro" (max_depth, min_samples_leaf; thêm n_estimators, max_features cho Random Forest).
Trên test, báo cáo Accuracy, Precision macro, Recall macro, F1 macro. Vẽ ma trận nhầm lẫn cho từng mô hình theo thứ tự Thấp, Trung bình, Cao.
Lưu outputs/pred_classification.csv (các dòng test, giữ mọi cột của data_split.csv và thêm pred_tree, pred_forest).
Lưu outputs/metrics_classification.csv (model, cv_f1_macro, accuracy, precision_macro, recall_macro, f1_macro).
Lưu ma trận nhầm lẫn: figures/cm_tree.png, figures/cm_forest.png.
```

Kiểm tra: dùng đúng tập test của bước 5.

### Bước 7. Phân tích sai số (người A)

```text
Viết 07_errors.py, đọc pred_regression.csv, pred_classification.csv và hai file metrics_*.csv trong outputs/. Chọn mô hình hồi quy và phân lớp tốt nhất theo điểm GroupKFold trên train, không chọn theo test.
Trên test:
- Hồi quy: theo age_group, wb_group, mineral_group, tính số mẫu, MAE, RMSE, sai số trung bình (dự đoán trừ thực tế). Liệt kê 10 mẫu sai nhiều nhất.
- Phân lớp: tỷ lệ dự đoán sai theo cùng các nhóm, số lần nhầm Thấp thành Cao và ngược lại.
Đánh dấu nhóm dưới 20 mẫu là chưa đủ để kết luận.
Lưu outputs/errors_regression.csv, outputs/errors_top10.csv, outputs/errors_classification.csv.
```

Kiểm tra: tổng số mẫu các nhóm trong mỗi chiều bằng số mẫu test.

### Bước 8. Phân cụm (người B)

```text
Viết 08_clustering.py, đọc outputs/data_features.csv. Lấy mỗi mix_id một dòng, chỉ dùng 7 thành phần, chuẩn hóa bằng StandardScaler. Không dùng age và strength.
- K-Means: k từ 2 đến 10, n_init=10; vẽ Elbow và Silhouette theo k.
- DBSCAN: vẽ đồ thị k-distance; thử min_samples = 5, 8, 14 với nhiều eps. Mỗi cấu hình ghi số cụm (không tính nhãn -1), tỷ lệ nhiễu, Silhouette trên các điểm không nhiễu và chỉ tính khi có ít nhất 2 cụm.
- Mô tả mỗi cụm bằng trung bình thành phần theo đơn vị gốc.
- Gắn nhãn cụm lại cho mọi dòng theo mix_id, lập bảng số mẫu, trung bình, độ lệch chuẩn strength theo cụm và age_group, vẽ boxplot.
Khi so sánh, ghi rõ Silhouette của DBSCAN đã bỏ điểm nhiễu nên không ngang hàng hoàn toàn với K-Means.
Lưu outputs/cluster_metrics.csv, cluster_profile.csv, cluster_labels.csv, cluster_strength.csv.
Lưu figures/elbow.png, silhouette.png, k_distance.png, cluster_boxplot.png.
```

Kiểm tra: báo cáo đủ số cụm, tỷ lệ nhiễu, Silhouette.

### Bước 9. Luật kết hợp (người B)

```text
Viết 09_rules.py, đọc outputs/data_split.csv.
Rời rạc hóa:
- age: dùng age_group
- slag, fly_ash, superplasticizer: "không dùng", "thấp", "cao" (thấp/cao chia theo trung vị các giá trị > 0)
- cement, water, coarse_agg, fine_agg: 3 mức theo phân vị 1/3 và 2/3
- thêm strength_level
Mã hóa one-hot kiểu bool. Chạy apriori và fpgrowth của mlxtend với cùng min_support (thử 0.05, 0.10, 0.15), min_confidence = 0.6.
Kiểm tra hai thuật toán cho cùng tập phổ biến, đo thời gian trung bình qua 10 lần chạy.
Lưu bảng so sánh (min_support, thuật toán, số tập phổ biến, thời gian) vào outputs/rules_so_sanh.csv và luật được chọn vào outputs/rules.csv.
Giữ luật có vế phải là một mức cường độ và Lift > 1. Bỏ luật thừa (vế trái dài hơn mà Confidence không tăng). Chọn tối đa 5 luật, ghi Support, Confidence, Lift và diễn giải mỗi luật một câu.
```

Kiểm tra: số tập phổ biến của hai thuật toán bằng nhau ở mỗi min_support.

### Bước 10. Kho dữ liệu và OLAP (người B)

```text
Viết 10_olap.py dùng sqlite3 và pandas, đọc outputs/data_features.csv.
Database lưu tại outputs/concrete_dw.db, chạy lại thì ghi đè bảng cũ.
Lược đồ sao:
- fact_test(test_id, age_id, wb_id, mineral_id, strength)
- dim_age(age_id, age, age_group)
- dim_wb(wb_id, wb_group)
- dim_mineral(mineral_id, mineral_group)
Tính số mẫu, trung bình, độ lệch chuẩn mẫu (ddof=1) từ dòng gốc. SQLite không có hàm STDEV, nên join bằng SQL rồi tính bằng pandas.
Thực hiện:
- Roll-up: từ (age_group, wb_group, mineral_group) lên age_group
- Drill-down: từ age_group xuống age (ngày)
- Slice: age_group = "28 ngày"
- Dice: age_group thuộc {"28 ngày", ">28 ngày"}, wb_group = "<0.40", mineral_group thuộc {"Có xỉ", "Xỉ và tro bay"}
- Pivot: hàng là age_group, cột là wb_group
Xuất ra outputs/: olap_rollup.csv, olap_drilldown.csv, olap_slice.csv, olap_dice.csv, olap_pivot.csv.
```

Kiểm tra: tổng số mẫu sau Roll-up bằng số dòng của fact_test.

### Bước 11. Viết báo cáo (mỗi người tự làm)

```text
Tôi gửi kèm các bảng và hình từ bước 1 đến bước 10. Viết báo cáo theo thứ tự: bài toán và dữ liệu; khảo sát và tiền xử lý; luật kết hợp; phân cụm; phân lớp; hồi quy; kho dữ liệu và OLAP; kết luận.
Văn phong:
- Câu ngắn, cụ thể, chỉ dùng số liệu trong bảng tôi gửi. Thiếu số nào thì hỏi.
- Không phóng đại ý nghĩa, không dùng tính từ quảng cáo.
- Không viết "nhiều nghiên cứu cho thấy" khi không có nguồn.
- Không in đậm tùy tiện, không nối câu bằng dấu gạch dài.
Kết luận gồm: phân tích sai số theo tuổi và cấp phối; 3 hướng cải thiện dựa trên lỗi đã thấy ở bước 7; lưu ý rằng kết quả dùng cho học tập và cần kiểm chứng thực nghiệm trước khi áp dụng trong thiết kế.
```

Kiểm tra: đối chiếu từng con số trong báo cáo với file trong outputs/.
