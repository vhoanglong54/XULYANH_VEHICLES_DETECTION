# Trạng thái kiểm chứng

Cập nhật 2026-12-11. Đây là snapshot; khi tiếp tục phải kiểm tra Git, PR, Issues và file thật.

## Repo và công việc

- main trên GitHub ở f8be03d24fbbcfb5d93492152154ef917791f363. Nhánh chore/19-source-only-repo-cleanup đã push và PR #20 đang mở; thay đổi này chưa vào main.
- Trên branch #19 đã bỏ docs/PROJECT_PLAN.md và reports/, rút gọn README, CONTRIBUTING, docs/DATA.md, mẫu Issue/PR và ghi phạm vi repo mã nguồn. PDF cùng detai.txt vẫn được giữ làm yêu cầu gốc.
- Issues #14–#17 (viết báo cáo) và #18 (Project board) đã đóng với lý do not_planned. Issues #2–#13 vẫn là backlog kỹ thuật, có tiền tố giai đoạn và quan hệ Blocked by. #19 theo dõi PR dọn repo.
- Kiểm tra cục bộ trên branch: pytest 3/3, compileall, parse YAML, liên kết Markdown cục bộ và git diff --check đều đạt. CI của PR cần xác minh lại trên head mới nhất.

## Dữ liệu

- Vehicle-10 bản giải nén có 36.006 ảnh khớp metadata/ZIP theo path và kích thước; 20.756 ảnh là ứng viên bốn lớp. Có 2 cặp trùng byte motorcycle nằm qua train/validation gốc. Chi tiết và giới hạn ở docs/DATA.md.
- Chưa giải mã/rà nhãn toàn bộ, kiểm ảnh gần trùng quy mô lớn hoặc tạo test độc lập. Không gộp taxi/minibus khi chưa rà và chốt quy tắc.
- Chưa có manifest bốn nhãn, loader, mô hình huấn luyện hoặc demo chạy thật. Dữ liệu gốc và weights không nằm trong Git.

## Phụ thuộc gần nhất

- #2 mời hai thành viên để có reviewer khác tác giả. #3 kiểm kê/giải mã ảnh có thể bắt đầu song song. PR #20 cần CI xanh và review trước khi merge; không bypass bảo vệ main.
