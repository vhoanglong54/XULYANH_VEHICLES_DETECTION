# Bàn giao

Người dùng đã duyệt triển khai/commit/push và bàn giao. Quy trình mới chỉ cần người dùng duyệt PR để merge, không chờ approval thành viên khác; GitHub đã bỏ yêu cầu một approval. Không tự suy rằng các PR hiện tại đã được người dùng duyệt merge.

Quân = TV2 (`quanpt090706`), Thư = TV3 (`UThuu`); Issue đã gán đúng tài khoản, bình luận bàn giao có @mention và link tài liệu. Quân bắt đầu Bước 02 — Rà ảnh trùng, gần trùng và nhãn nghi vấn; Thư chuẩn bị Bước 05 — Chốt hợp đồng dự đoán chung cho Model và App bằng mapping nháp/mock rồi làm giao diện. Có thể chuẩn bị trên nhánh phụ thuộc, không đợi thêm vòng review.

TV1 đã push PR hạ tầng #20, kiểm định ảnh #21, chính sách nhãn nháp #22 và công cụ manifest nháp #23; cả bốn CI xanh ở lần kiểm cuối. Hai PR đầu sẵn sàng để người dùng duyệt. Hai PR sau chờ bảng rà và quyết định dữ liệu thật; tool manifest đã đạt 35 test, metadata thật 20.756 hàng pending, chưa tạo split train/test. Train chờ loader/hợp đồng. Xem .ai/STATE.md cho bằng chứng và docs/TASK_ORDER.md để mở Issue theo tên.

Khi tiếp tục: kiểm head/CI trước; merge PR hạ tầng rồi kiểm định ảnh khi người dùng duyệt, đồng bộ các branch con với main nếu cần. Nhận bảng Quân, chốt chính sách cùng người dùng, chạy manifest thật và bàn giao cho loader. Không tải lại dataset hoặc sửa nguồn.

Lần rà mới nhất đã thêm docs/REQUIREMENTS_CHECK.md và docs/TV1_CODE_MAP.md; audit sửa scope rỗng/path alias, manifest kiểm thêm actual_ratios. Test nhánh kiểm định 10, nhãn 13, manifest tổng hợp 40 đều đạt. Xem section rà soát trong STATE; quy tắc giao Issue chi tiết đã được lưu trong AGENTS/mẫu Issue.

Readiness GitHub: Bước 02 của Quân và Bước 05 của Thư đã bỏ Blocked by và gắn status:ready; điều kiện hoàn tất dữ liệu/mapping vẫn trong body. Đừng thêm lại quan hệ chặn chỉ vì Issue đầu vào chưa đóng nếu nhánh/mã đã sẵn sàng để bắt đầu.

Bước 06 của Quân cũng ready cho phần mã/fixture dựa trên schema manifest; Issue/bình luận bàn giao đã cập nhật. Quân ưu tiên rà dữ liệu trước; chỉ phần kiểm thử loader thật chờ manifest.
