# Quy ước bài tập lớn: Ước lượng cường độ chịu nén của bê tông

## Dữ liệu & cột
- Nguồn: UCI Concrete Compressive Strength, file `data/Concrete_Data.xls` (không sửa tay).
- Đổi tên cột theo đúng thứ tự: `cement`, `slag`, `fly_ash`, `water`, `superplasticizer`, `coarse_agg`, `fine_agg`, `age`, `strength`.
- Đơn vị: thành phần là `kg/m3`, `age` là ngày, `strength` là `MPa`.
- Biến `wb` (N/CKD) là tỷ lệ nước trên tổng chất kết dính: `water / (cement + slag + fly_ash)`.

## Công cụ
- Python, `pandas`, `numpy`, `matplotlib`, `scikit-learn`, `mlxtend`.

## Cấu trúc & đường dẫn
- `data/`: dữ liệu gốc (chỉ đọc, không sửa tay).
- `src/`: mã nguồn, mỗi bước là một file `.py`.
- `outputs/`: file CSV và database (kết quả trung gian & đầu ra).
- `figures/`: hình ảnh PNG.
- Trong code luôn dùng `pathlib` để lấy đường dẫn tương đối theo vị trí file `.py`, và tự tạo `outputs/` cùng `figures/` nếu chưa có (`mkdir(parents=True, exist_ok=True)`).
- Giữ đúng tên file và tên cột theo prompt (hai người dùng chung kết quả).

## Quy tắc thực thi & đánh giá
- Dùng `random_state = 42` ở mọi chỗ có yếu tố ngẫu nhiên.
- Mỗi bước đọc kết quả bước trước từ `outputs/` và ghi kết quả mới vào `outputs/`.
- Hình lưu vào `figures/` (PNG).
- CSV luôn lưu với `encoding="utf-8-sig"`.
- Không dùng `strength` làm đầu vào cho mô hình hay phân cụm.
- Không tự đặt số liệu; nhận xét chỉ dựa trên kết quả chạy thực tế do người dùng gửi lại (hoặc output chạy được).

## Ngôn ngữ & chú thích
- Trả lời bằng tiếng Việt.
- Code có chú thích ngắn gọn bằng tiếng Việt.
