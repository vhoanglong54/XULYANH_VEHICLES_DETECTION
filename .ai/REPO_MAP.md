# Bản đồ workspace

- `YeuCau_DoAn_XuLyAnh.pdf`: quy định gốc; chỉ mở lại khi cần đối chiếu yêu cầu.
- `detai.txt`: mô tả đề tài 20 và liên kết Kaggle gợi ý.
- `archive.zip`, `archive/data/`: từng có ở checkpoint cũ nhưng vắng mặt khi kiểm tra 2026-12-11; chỉ tham chiếu lại nếu người dùng cung cấp hoặc file xuất hiện.
- `Vehicle-10/`: repo GitHub clone; `README.md` chứa mô tả, thống kê do tác giả công bố và link ZIP. `image/Vehicle-10.png` chỉ là ảnh ghép ví dụ. `src/`, `scripts/` là mã nguồn huấn luyện 10 lớp, không phải mã đồ án đã xây.
- `vehicle-10.zip`: ZIP dữ liệu Vehicle-10 do người dùng tải, khoảng 6,09 GB; không giải nén lại/kiểm tra toàn ZIP nếu chưa cần.
- `Vehicle-10/vehicle-10/`: dữ liệu Vehicle-10 đã giải nén **bên trong repo clone**, gồm 10 thư mục lớp và `train_meta.json`, `valid_meta.json`; đã đối chiếu đầy đủ đường dẫn và kích thước với ZIP. Git hiện báo `vehicle-10/` là untracked; tránh vô tình đưa dữ liệu vào commit sau này.
- `.ai/`: bộ nhớ dự án; `.agents/skills/checkpoint/` và `.agents/skills/resume/`: quy trình cập nhật/khôi phục ngữ cảnh.
- `D:/xulyanh_final` là khung repo đồ án hiện có, chứa `README.md`, `CONTRIBUTING.md`, `pyproject.toml`, `.gitignore`, `configs/`, `data/`, `docs/`, `src/vehicle_classifier/`, `scripts/`, `tests/`, `app/`, `models/`, `runs/`, `reports/`. `docs/PROJECT_PLAN.md` đối chiếu yêu cầu PDF; `docs/DATA.md` ghi kiểm định dữ liệu.
- `.github/ISSUE_TEMPLATE/task.yml` và `.github/pull_request_template.md` giữ mẫu giao việc/review; `.github/workflows/ci.yml` kiểm tra Python trên PR và `main` mà không cần dataset. `tests/test_check_source.py` kiểm tra script metadata bằng fixture. Chỉ mục Issues nằm trong `docs/PROJECT_PLAN.md`.
- `scripts/audit_vehicle10.py`: giải mã bốn lớp ứng viên; `tests/test_audit_vehicle10.py` dùng ảnh fixture thật. Kết quả cục bộ ở `runs/data-audit/`, được Git bỏ qua; tổng hợp kiểm chứng ở `docs/DATA.md`.
