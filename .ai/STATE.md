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

## Rà soát logic và yêu cầu lần cuối

Ngày 2026-12-11 đọc trực tiếp ba trang PDF và detai.txt: pipeline classification bốn lớp và backlog bao phủ phần mã yêu cầu; mô hình huấn luyện, so sánh, đánh giá, demo và báo cáo khoa học vẫn chưa hoàn tất. docs/REQUIREMENTS_CHECK.md có ma trận yêu cầu/bằng chứng/việc thiếu và nguồn chính thức; docs/TV1_CODE_MAP.md chỉ vị trí mã theo branch/worktree. Đã lưu cách giao Issue cụ thể trong AGENTS.md và thêm trường đầu vào/cách bắt đầu, bàn giao vào mẫu Issue, không thêm vòng duyệt.

Rà mã tái hiện rồi sửa: audit không còn báo thành công khi không có ứng viên, từ chối path alias có thể đếm ảnh hai lần và xử lý path dấu chấm bằng lỗi rõ ràng; validator manifest đối chiếu tỉ lệ thực tế với số ảnh. Nhánh kiểm định có 10 test đạt, chính sách nhãn 13 test đạt, nhánh manifest tổng hợp 40 test đạt. Đã kiểm 20.756 path metadata thật là canonical, không quét lại pixel khi thay đổi không ảnh hưởng ảnh hợp lệ. Kiểm 11 Issue có phụ thuộc hợp lệ, không vòng; mẫu Issue YAML và link nội bộ đạt. Các thay đổi được commit/push qua bốn PR hiện hữu; xác minh CI trên head cuối qua GitHub trước khi báo hoàn tất.

## Điều chỉnh readiness trên GitHub

Người dùng thấy mọi việc hiện Blocked do quan hệ dependencies/blocked_by còn trỏ Issue mở. Đã bỏ quan hệ Bước 02 → Bước 01 vì kiểm định đã bàn giao trên branch; bỏ chặn Bước 05 → Bước 03 cho phần viết hợp đồng/mock. Hai Issue gắn status:ready, body ghi rõ bắt đầu ngay và phần cần chốt sau. Các việc cần manifest/model/test thật vẫn giữ phụ thuộc. docs/TASK_ORDER.md và AGENTS.md phân biệt đầu vào để hoàn tất với điều kiện bắt đầu.

Bổ sung readiness: Bước 06 — Xây loader, resize, normalize và augmentation đã có schema/fixture từ PR manifest nên bỏ Blocked by và gắn status:ready. Quân ưu tiên Bước 02 rồi viết loader; điều kiện chạy thật vẫn cần manifest/policy. Bước 09/10/11 còn chờ model/kết quả/giao diện thật, giữ phụ thuộc; chưa có baseline để so sánh hoặc tích hợp.
