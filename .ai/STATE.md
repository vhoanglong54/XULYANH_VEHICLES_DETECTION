# Trạng thái kiểm chứng

Cập nhật 2026-12-11; trạng thái mới nhất nằm trong GitHub Issue/PR.

## Quy trình và phân công

- Người dùng yêu cầu triển khai phần TV1 có thể làm, commit/push, bàn giao và cập nhật Issue. Đã giao Quân (`quanpt090706`, TV2) các bước 02/06/09; Thư (`UThuu`, TV3) các bước 05/07/10/11 qua Assignees và bình luận @mention kèm đầu vào/đầu ra/lệnh/hướng dẫn trong từng Issue.
- Quy trình mới: người dùng duyệt PR là đủ. Đã đặt GitHub required_approving_review_count=0, bỏ review request bắt buộc ở PR #20/#21; giữ PR, CI python-checks và bảo vệ main. Quyết định dữ liệu được duyệt chung cùng PR, không buộc Quân/Thư cùng ký. Không coi yêu cầu rút gọn quy trình là đã duyệt merge PR cụ thể.
- Bản đồ và hướng dẫn đã push: docs/TASK_ORDER.md, docs/DATA_REVIEW_GUIDE.md. main vẫn f8be03d, các PR chưa merge. Issue hạ tầng và kiểm định ảnh gắn status:implemented (xong triển khai, chờ người dùng duyệt); các bước 03/04/08 gắn status:blocked do thiếu đầu vào thật.

## Phần TV1 đã triển khai

- Hạ tầng — Dọn repo mã nguồn để nhóm cùng phát triển: PR #20, branch chore/19-source-only-repo-cleanup. Hướng dẫn, naming và phân công đã push; quy trình duyệt mới đã push. Kiểm thử 3/3; CI xanh trên head 3288f9c, trước commit checkpoint cuối.
- Bước 01 — Kiểm kê nguồn và kiểm định ảnh Vehicle-10: PR #21, worktree D:/xulyanh_issue3. Mã đã đồng bộ hạ tầng, 6/6 test và CI đạt. Kiểm định 20.756 ảnh: tất cả giải mã được, 20.753 qua cổng, ba JPG chứa PNG. Lần chạy thật trước cho ba file kết quả trùng SHA-256; đợt này không quét lại ảnh khi chỉ đồng bộ tài liệu.
- Bước 03 — Chốt bốn nhãn, quy tắc chọn ảnh và ảnh minh chứng: PR draft #22, worktree D:/xulyanh_issue5. Có mapping, chính sách nháp, CSV hash bốn ảnh, script xuất và test; 9/9 test, xuất lại bốn ảnh thật thành công, CI đạt. Còn thiếu bảng rà của Quân và người dùng chốt chính sách/số lượng. Không yêu cầu thêm approval của Quân/Thư.
- Bước 04 — Tạo manifest sạch và chia train/validation/test: PR draft #23, worktree D:/xulyanh_issue6, branch feature/6-reviewed-manifest. Công cụ prepare/build/validate, tài liệu docs/MANIFEST.md, 35/35 test và CI đạt. Đã prepare metadata thật ra 20.756 hàng pending; build từ chối đúng với mã 2 và không tạo split chưa duyệt. Chưa có manifest thật vì cần kết quả bước 02/03. Kiểm nhóm/cặp trùng/hash/nhãn, seed, checksum khóa test; heuristic không đảm bảo tìm mọi cách chia khả thi.
- Bước 08 — Huấn luyện mô hình đầu tiên và viết suy luận: chưa triển khai train thật, chờ loader của Quân (Bước 06) và hợp đồng của Thư (Bước 05). Chưa chốt framework/model; không tự tạo metric hoặc weights.

## Dữ liệu và giới hạn

Vehicle-10 do người dùng chuẩn bị: 36.006 ảnh nguồn, 20.756 ứng viên bốn lớp. Chưa gộp taxi/minibus, không sửa nguồn. Sơ bộ cục bộ có năm cặp trùng byte và 83 cặp ứng viên pHash ngoài cặp byte, trong đó 32 khác lớp; script/CSV ở runs/data-audit/ chưa được review, chưa phải quyết định loại/sửa. Quân đã được giao tái tạo công cụ và bảng quyết định trong Issue Bước 02.

## Kiểm tra cuối giai đoạn

Đã kiểm trực tiếp: PR #20/#21/#22/#23 đều có python-checks success trên head 3288f9c/b7e5d4c/dabd3c4/fd06869. Bốn worktree sạch, đã push. Cả bảy Issue TV2/TV3 đúng assignee; các bình luận bàn giao hiện hành đã sửa theo quy trình chỉ người dùng duyệt. PR #20/#21 không còn review request bắt buộc; #22/#23 vẫn draft vì thiếu dữ liệu thật. Checkpoint cuối chỉ cập nhật tài liệu trạng thái, không đổi mã.
