# Yêu cầu bền vững

Nguồn ưu tiên: YeuCau_DoAn_XuLyAnh.pdf và đề tài 20 trong detai.txt. Theo người dùng thuật lại, giảng viên cho phép bổ sung dữ liệu ngoài nguồn gợi ý nếu vẫn đúng đề tài; chưa có văn bản xác nhận riêng.

## Phần mã của repo

- Classification loại xe nổi bật hoặc ảnh crop chứa xe, đúng bốn nhãn: xe máy, ô tô, xe tải, xe buýt. Đếm nhiều xe là mở rộng cần detection riêng.
- Dataset ảnh thực tế có nguồn, quy trình chọn, kích thước, định dạng, số lớp, ý nghĩa nhãn, tỉ lệ train/validation/test và ảnh mẫu. Tiền xử lý resize, normalize, augmentation khi phù hợp.
- Ít nhất một pipeline nạp ảnh → tiền xử lý → mô hình → nhãn/score. Ghi lý do chọn mô hình, input/output và cấu hình. Nếu dùng deep learning: train/val/test, loss, accuracy, epoch, batch size, optimizer và learning rate.
- Demo nhận ảnh từ máy hoặc camera, chạy đúng pipeline và hiển thị ảnh, nhãn, score.
- Đánh giá classification bằng Accuracy, Precision, Recall, F1; so sánh mô hình và cách tiền xử lý trên cùng split; phân tích lỗi và giới hạn. Không hứa hiệu năng trên ảnh mới khi chưa đo.

PDF còn yêu cầu một báo cáo khoa học riêng. Việc viết và theo dõi báo cáo nằm ngoài repo mã nguồn theo quyết định của người dùng.
