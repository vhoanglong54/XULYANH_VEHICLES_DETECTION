# Trạng thái kiểm chứng

Cập nhật 2026-12-11. Đây là snapshot; khi tiếp tục phải kiểm tra Git, PR, Issues và file thật.

## Repo và công việc

- main trên GitHub ở f8be03d24fbbcfb5d93492152154ef917791f363. Nhánh chore/19-source-only-repo-cleanup đã push và PR #20 đang mở; thay đổi này chưa vào main.
- Trên branch #19 đã bỏ docs/PROJECT_PLAN.md và reports/, rút gọn README, CONTRIBUTING, docs/DATA.md, mẫu Issue/PR và ghi phạm vi repo mã nguồn. PDF cùng detai.txt vẫn được giữ làm yêu cầu gốc.
- Issues #14–#17 (viết báo cáo) và #18 (Project board) đã đóng not_planned. Issues đang mở được đặt tên `Bước 1` đến `Bước 13` theo thứ tự nhận việc gợi ý; quan hệ Blocked by vẫn quyết định phụ thuộc. PR #20 mang tên Bước 2, PR #21 mang tên Bước 3.
- PR #21 trên branch `feature/3-dataset-decode-audit` đã push, CI xanh, chưa merge. PR #20 trên branch hiện tại cũng CI xanh sau cập nhật quy ước tên Issue/PR. Cả hai PR vẫn chờ reviewer khác tác giả.
- Kiểm tra cục bộ trên branch: pytest 3/3, compileall, parse YAML, liên kết Markdown cục bộ và git diff --check đều đạt; mẫu Issue mới parse được.

## Dữ liệu

- Vehicle-10 bản giải nén có 36.006 ảnh khớp metadata/ZIP theo path và kích thước; 20.756 ảnh là ứng viên bốn lớp. Có 2 cặp trùng byte motorcycle nằm qua train/validation gốc. Chi tiết và giới hạn ở docs/DATA.md.
- Trên PR #21 đã giải mã đủ 20.756 ứng viên bốn lớp và ghi ba ảnh sai đuôi JPG/PNG; chưa vào main. Chưa rà nhãn toàn bộ, kiểm ảnh gần trùng quy mô lớn hoặc tạo test độc lập. Không gộp taxi/minibus khi chưa rà và chốt quy tắc.
- Chưa có manifest bốn nhãn, loader, mô hình huấn luyện hoặc demo chạy thật. Dữ liệu gốc và weights không nằm trong Git.

## Phụ thuộc gần nhất

- Bước 1 (#2): người dùng mời hai thành viên. Reviewer kiểm tra PR #20 (Bước 2), squash merge; sau đó đồng bộ và review PR #21 (Bước 3). Bước 4 (#4) bắt đầu sau khi Bước 3 được merge. Không bypass bảo vệ main.
