# Trạng thái hiện tại

Cập nhật: 2026-12-11. Đây là snapshot; phiên sau cần kiểm tra lại filesystem thực tế.

## Đã xác minh trực tiếp

- Đã đọc lại `AGENTS.md`, `YeuCau_DoAn_XuLyAnh.pdf` (3 trang) và `detai.txt`. Bài toán chính là classification đúng bốn nhãn xe máy, ô tô, xe tải, xe buýt; PDF cho phép nguồn dữ liệu tự chọn/bổ sung nếu mô tả nguồn và quy trình.
- `vehicle-10.zip` có 36.019 entry: 36.006 ảnh, 2 JSON metadata, 11 thư mục. `Vehicle-10/vehicle-10/` có đủ 36.006 ảnh thuộc 10 thư mục; mọi path trong `train_meta.json` (28.804) và `valid_meta.json` (7.202) đều tồn tại, không dư/thiếu, không rỗng, nhãn số khớp tên thư mục và kích thước từng file khớp ZIP. Train/valid không trùng đường dẫn. Ảnh có 35.976 JPG, 17 JPEG, 13 PNG (không phân biệt hoa thường).
- Bốn thư mục cần cho đề tài: `motorcycle` 4.438, `car` 8.540, `truck` 3.714, `bus` 4.064, tổng 20.756 mục metadata (train 16.604, valid 4.152). Vehicle-10 chưa có test độc lập. README ghi 30.006 trong đoạn văn, nhưng bảng lớp/metadata/file thực tế là 36.006.
- Từ CRC+kích thước ZIP và xác nhận SHA-256 trên 12 ảnh: 6 cặp ảnh trùng byte trong 10 lớp, gồm 3 cặp nằm ở cả train và valid. Trong bốn lớp cần dùng có 5 cặp, trong đó 2 cặp `motorcycle` vượt qua train/valid. Chưa kiểm tra ảnh gần trùng trên toàn tập.
- Dùng PIL `verify()` cho mẫu cố định 48 ảnh thuộc bốn lớp chính, `taxi`, `minibus` (8/lớp): không thấy ảnh lỗi trong mẫu. Xem trực quan một số ảnh: `minibus/003300_01.jpg` trông là xe tải; `bus/001169_09.jpg` trông là xe nhà lưu động. Đây là dấu hiệu nhiễu nhãn, chưa phải đo tỉ lệ nhiễu toàn tập.
- Nhiều tên dạng `NNNNNN_NN` cùng tiền tố xuất hiện ở hai split; vài cặp xem trực quan là ảnh các xe khác nhau. Không dùng tiền tố số này làm nhóm chống leakage khi chưa có bằng chứng nguồn/scene.
- `archive.zip` và `archive/data/` từng được ghi nhận trong checkpoint cũ nhưng hiện đều không tồn tại tại workspace. `Vehicle-10/vehicle-10/` vẫn là untracked trong repo Git `Vehicle-10/`.
- Workspace `D:/xulyanh_final` có khung repo cục bộ: `README.md`, `CONTRIBUTING.md`, `.gitignore`, `pyproject.toml`, `configs/`, `data/`, `docs/`, `src/vehicle_classifier/`, `scripts/check_source.py`, `tests/`, `app/`, `models/`, `runs/`, `reports/` và thư mục `.git`. Kiểm tra bằng liệt kê đường dẫn và đọc file cấu hình ngày 2026-12-11; sau đó đã bổ sung `.github/` cho quy trình cộng tác.
- `pyproject.toml` hiện chưa khai báo runtime dependency; test mới tập trung vào script kiểm tra cấu trúc nguồn, chưa có test pipeline/mô hình. GitHub Project chưa được thiết lập tại checkpoint này.
- Trong lượt thiết lập repo này, đã đọc lại PDF 3 trang bằng `pypdf` và `detai.txt`: classification bốn nhãn, dữ liệu/split, mô hình, so sánh, đánh giá, demo và báo cáo đều có trong `docs/PROJECT_PLAN.md`. Repo GitHub `vhoanglong54/XULYANH_VEHICLES_DETECTION` được kiểm tra qua API: public, Issues bật, `main` mặc định, hiện chỉ có chủ repo là collaborator; `git ls-remote` chưa có ref khi kiểm tra ban đầu.
- Đã tạo GitHub Issues [#1–#18](https://github.com/vhoanglong54/XULYANH_VEHICLES_DETECTION/issues) và năm nhãn `area:*` qua API; Issues có vai trò đề xuất, phụ thuộc và tiêu chí nghiệm thu. #2 (mời thành viên) và #18 (Project board) gán cho chủ repo; chưa gán task chuyên môn vì tài khoản của hai người còn lại chưa có trong repo. `docs/PROJECT_PLAN.md` có chỉ mục Issue.
- Đã thêm `CONTRIBUTING.md`, quy tắc handoff trong `AGENTS.md` và hai skill, mẫu Issue/PR, `.github/workflows/ci.yml` và ba test fixture nhỏ. Kiểm tra cục bộ: `python -X utf8 -m pytest -q` đạt 3/3; `compileall` đạt; YAML parse được. `git add --dry-run .` chỉ liệt kê code/tài liệu/PDF, không có ảnh, ZIP, weights hay repo nguồn.
- Commit khởi tạo `ccdd85c4e03884aa380d118c1e29c69669066dd9` đã push lên `origin/main` và `git ls-remote` xác nhận hash khớp. GitHub Actions run [48732403445](https://github.com/vhoanglong54/XULYANH_VEHICLES_DETECTION/actions/runs/48732403445) hoàn tất `success`, check `python-checks`. Cấu hình merge repo đã kiểm tra qua API: chỉ cho squash merge và tự xóa head branch sau merge.

## Chưa xác minh / chưa thực hiện

- Chưa đọc/giải mã toàn bộ 36.006 ảnh hay kiểm CRC toàn ZIP; phép kiểm hiện tại xác nhận sự đầy đủ về đường dẫn, số lượng và kích thước file, không chứng minh toàn bộ byte đều nguyên vẹn.
- Chưa kiểm định nhãn quy mô lớn, ảnh gần trùng, nguồn gốc từng ảnh, quyền tái phân phối hay hiệu năng trên ảnh mới. Không tự gộp `taxi`/`minibus` vào bốn nhãn.
- Chưa tạo manifest train/val/test, mô hình, ứng dụng hoạt động, kết quả đánh giá hoặc báo cáo. Ba test mới chỉ kiểm tra script cấu trúc metadata bằng fixture, không chứng minh chất lượng dữ liệu/mô hình.
- Tại checkpoint này, branch protection chưa áp dụng; cần kiểm tra lại sau khi cập nhật. GitHub Project cần OAuth scope `project`; credential Git đang có chỉ gồm `gist, repo, workflow`. Người dùng chưa cấp quyền này; #18 giữ việc tạo Project. Không lưu token vào repo.
