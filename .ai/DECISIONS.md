# Quyết định đã chốt

- Đề tài là classification đúng bốn nhãn xe máy, ô tô, xe tải, xe buýt. Đếm nhiều xe cần detection riêng và chỉ là mở rộng.
- Người dùng tự tải dataset. Không tải lại hoặc sửa dữ liệu nguồn nếu chưa được yêu cầu.
- Dùng D:/xulyanh_final làm repo cộng tác; main là nhánh lâu dài duy nhất. Mỗi task mã có Issue, branch, PR, kiểm thử và reviewer khác tác giả trước khi squash merge.
- GitHub Issues quản lý task và phụ thuộc. Không dùng GitHub Project board ở giai đoạn này; Issue #18 đã đóng với lý do không triển khai.
- Repo chỉ quản lý mã, cấu hình, kiểm thử, tài liệu kỹ thuật và checkpoint AI. Công việc viết báo cáo khoa học được quản lý ngoài repo; Issues #14–#17 đã đóng với lý do không triển khai tại đây. PDF và detai.txt vẫn là yêu cầu gốc cho phần mã.
- Mọi cập nhật Git/GitHub do trợ lý thực hiện cần người dùng duyệt phạm vi trong lượt hiện tại. Không suy quyền từ các lượt trước.
- Chưa chốt kiến trúc mô hình, framework giao diện hoặc quy tắc cuối cho taxi/minibus.

## Quyết định dữ liệu

- Nguồn Kaggle sshikamaru/car-object-detection chỉ có nhãn/box phát hiện ô tô, không đủ bốn lớp cho classification.
- Vehicle-10 là nguồn ứng viên cho car, motorcycle, truck, bus. Không tự gộp taxi vào car hay minibus vào bus; cần rà ảnh và chốt quy tắc.
- Theo README tác giả, Vehicle-10 tổng hợp/lọc từ hai nguồn Kaggle và cuộc thi TAU. Nguồn gốc từng ảnh chưa được nhóm kiểm chứng.
- Bộ Kaggle bốn lớp khoảng 400 ảnh không được chọn làm nguồn chính vì quá nhỏ. MIO-TCD cũng chưa chọn vì khác nguồn gợi ý và cần chính sách gộp lớp, kiểm tra domain ảnh.
- Hướng xử lý chưa triển khai: kiểm ảnh lỗi/nhãn/trùng, lập manifest, chia train/val/test chống rò rỉ, chỉ augmentation trên train và đo thêm ảnh ngoài nguồn. Tỉ lệ split chưa chốt.
