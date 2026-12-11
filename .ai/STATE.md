# Trạng thái kiểm chứng

Cập nhật 2026-12-11. Snapshot; kiểm tra Git, PR, Issues và file thật khi tiếp tục.

## Repo

- `origin/main` ở `f8be03d`; PR #20 dọn repo mở, CI xanh, chưa merge. Issue #2 mời thành viên do người dùng tự xử lý.
- Branch `feature/3-dataset-decode-audit` đã push và PR #21 mở vào `main`; chưa merge. CI trên commit mã `222cd2f` thành công. Người dùng đã duyệt commit/push/PR cho Issue #3 trong lượt 2026-12-11; các cập nhật Git/GitHub về sau vẫn cần duyệt phạm vi.
- Trên branch #3 có `scripts/audit_vehicle10.py`, test fixture, dependency Pillow và CI cài package, cùng kết quả tổng hợp trong `docs/DATA.md`. Kiểm tra cục bộ `pytest` 5/5, `compileall` và `git diff --check` đạt.

## Dữ liệu

- Đã giải mã toàn bộ 20.756 ảnh ứng viên thuộc motorcycle/car/truck/bus từ metadata Vehicle-10 bằng Pillow `Image.open` + `load`. Không có ảnh thiếu, rỗng, không giải mã được hoặc dưới 32 px mỗi cạnh.
- Ba file mang đuôi `.jpg` nhưng nội dung PNG: hai truck ở train, một car ở valid. 20.753 ảnh qua kiểm tra định dạng và kích thước; ba ảnh chờ review chính sách, không sửa/xóa nguồn. Chi tiết đường dẫn, phương pháp và bảng lớp ở `docs/DATA.md`.
- Kết quả cục bộ `runs/data-audit/{summary.json,issues.csv,dimensions.csv}` được Git bỏ qua. Bảng kích thước có 15.017 dòng và tổng count 20.756.
- Chưa rà nhãn toàn tập, ảnh gần trùng, tạo manifest hoặc test độc lập. Taxi/minibus chưa gộp. Hai cặp motorcycle trùng byte qua split gốc vẫn chờ Issue #4.

## Phụ thuộc

- Cần reviewer khác tác giả cho PR #20 và PR #3; không bypass bảo vệ `main`. #4 phụ thuộc #3, #5 phụ thuộc #4, #6 phụ thuộc #3–#5.
