# Quyết định đã chốt

- Đề tài là classification đúng bốn nhãn xe máy, ô tô, xe tải, xe buýt. Đếm nhiều xe cần detection riêng và chỉ là mở rộng.
- Người dùng tự tải dataset. Không tải lại hoặc sửa dữ liệu nguồn nếu chưa được yêu cầu.
- Dùng D:/xulyanh_final làm repo cộng tác; main là nhánh lâu dài duy nhất. Mỗi task mã có Issue, branch, PR, kiểm thử và người dùng duyệt PR trước khi squash merge. Theo yêu cầu mới, bỏ approval bắt buộc từ thành viên khác; GitHub đặt required_approving_review_count=0, giữ PR và CI.
- GitHub Issues quản lý task và phụ thuộc. Backlog mã gồm 11 bước đánh số liên tục `Bước 01` đến `Bước 11`, tiêu đề `Bước NN [TVx]: tên việc`; số `#` của GitHub là ID liên kết, không phải thứ tự và không đổi được. Issue hạ tầng có tiền tố `Hạ tầng [TVx]`, ngoài dãy 11 bước. Bản đồ bước ↔ Issue nằm ở `docs/TASK_ORDER.md`. TV1 phụ trách #3, #5, #6, #8 và #19; TV2 phụ trách #4, #7, #9; TV3 phụ trách #10, #11, #12, #13. Người phụ trách góp ý kỹ thuật có thể ghi trong Issue nhưng không phải điều kiện merge. Không dùng GitHub Project board ở giai đoạn này.
- Repo chỉ quản lý mã, cấu hình, kiểm thử, tài liệu kỹ thuật và checkpoint AI. Công việc viết báo cáo khoa học được quản lý ngoài repo; các Issues hành chính/báo cáo/Project board #2 và #14–#18 đã xóa. PDF và detai.txt vẫn là yêu cầu gốc cho phần mã.
- Người dùng duyệt phạm vi cập nhật Git/GitHub; ủy quyền tiếp tục trong cùng nhiệm vụ, không hỏi lại cho mỗi commit/push/Issue. Merge cần người dùng duyệt PR cụ thể; chấp nhận duyệt qua chat hoặc bình luận PR.
- Chưa chốt kiến trúc mô hình, framework giao diện hoặc quy tắc cuối cho taxi/minibus.
- Người dùng xác nhận TV2 là Quân (`quanpt090706`), TV3 là Thư (`UThuu`); TV1 là `vhoanglong54`. Gán Assignees/Reviewers và nhắc tài khoản theo mapping này.

## Quyết định dữ liệu

- Nguồn Kaggle sshikamaru/car-object-detection chỉ có nhãn/box phát hiện ô tô, không đủ bốn lớp cho classification.
- Vehicle-10 là nguồn ứng viên cho car, motorcycle, truck, bus. Không tự gộp taxi vào car hay minibus vào bus; cần rà ảnh và chốt quy tắc.
- Theo README tác giả, Vehicle-10 tổng hợp/lọc từ hai nguồn Kaggle và cuộc thi TAU. Nguồn gốc từng ảnh chưa được nhóm kiểm chứng.
- Bộ Kaggle bốn lớp khoảng 400 ảnh không được chọn làm nguồn chính vì quá nhỏ. MIO-TCD cũng chưa chọn vì khác nguồn gợi ý và cần chính sách gộp lớp, kiểm tra domain ảnh.
- Hướng xử lý chưa triển khai: kiểm ảnh lỗi/nhãn/trùng, lập manifest, chia train/val/test chống rò rỉ, chỉ augmentation trên train và đo thêm ảnh ngoài nguồn. Tỉ lệ split chưa chốt.
