# Mục tiêu và yêu cầu bền vững

## Nguồn ưu tiên

- `YeuCau_DoAn_XuLyAnh.pdf`: yêu cầu chung của học phần Xử lý ảnh số, 3 trang.
- `detai.txt`: đề tài 20, “Ứng dụng nhận dạng phương tiện giao thông”; nhiệm vụ **classification**, bốn nhãn **xe máy, ô tô, xe tải, xe buýt**. Nguồn gợi ý: https://www.kaggle.com/datasets/sshikamaru/car-object-detection.
- Theo người dùng thuật lại, giảng viên cho phép bổ sung dữ liệu ngoài nguồn gợi ý nếu vẫn đúng nhãn và các yêu cầu dữ liệu khác. Chưa có văn bản xác nhận riêng của giảng viên.

## Điều kiện đồ án từ PDF

- Dataset ảnh thực tế phù hợp; nguồn Kaggle/HuggingFace/GitHub hoặc tự thu thập, nêu công cụ và quy trình thu thập/bổ sung. Mô tả kích thước, định dạng, số lớp và ý nghĩa, tỉ lệ train–validation–test, ảnh minh họa. Tiền xử lý resize, normalize, augmentation khi cần. Không có minh chứng ảnh/dataset thì đồ án không hợp lệ.
- Ít nhất một pipeline xử lý ảnh/nhận dạng hoàn chỉnh; giải thích lý do chọn mô hình, input–output và sơ đồ. Nếu dùng deep learning: train/val/test, biểu đồ loss và accuracy, epoch, batch size, optimizer, learning rate.
- Demo chạy được: chọn ảnh từ máy **hoặc** chụp bằng camera; chạy pipeline, hiển thị ảnh kết quả cùng nhãn/điểm dự đoán. Ứng dụng web hoặc desktop đều được chấp nhận. Đếm từng loại xe trong khung hình chỉ là mở rộng gợi ý của `detai.txt`.
- Đánh giá classification bằng Accuracy, Precision, Recall, F1; PDF liệt kê bảng so sánh giữa các mô hình **và** giữa các kỹ thuật tiền xử lý; minh họa ảnh gốc/kết quả; phân tích lỗi, giới hạn dữ liệu và hướng cải thiện.
- PDF còn yêu cầu báo cáo khoa học tối thiểu 40 trang, cấu trúc 8 phần, hình quá trình xử lý, pseudo-code/mô tả thuật toán và tài liệu tham khảo IEEE. Người dùng đã yêu cầu tạm hoãn bàn về báo cáo khi đang chọn cấu trúc/dữ liệu; yêu cầu PDF vẫn có hiệu lực.

## Mục tiêu ứng dụng

- Ưu tiên phân loại loại xe nổi bật trong ảnh hoặc ảnh crop chứa một xe. Ảnh demo mới ngoài nguồn huấn luyện là đầu vào hợp lệ về mặt thiết kế; chất lượng tổng quát hóa trên ảnh mới phải được đo, không được hứa trước.
