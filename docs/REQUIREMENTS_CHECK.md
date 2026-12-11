# Đối chiếu yêu cầu và hướng triển khai

Đối chiếu trực tiếp ngày 2026-12-11 với cả ba trang `YeuCau_DoAn_XuLyAnh.pdf` và `detai.txt` đề tài 20. Trạng thái bên dưới phản ánh phần mã đã push trên các PR, chưa phải toàn bộ kết quả trong `main`; xem Issue/PR cho tiến độ mới nhất. Việc viết báo cáo khoa học được quản lý ngoài repo theo yêu cầu người dùng.

## Phạm vi bài toán và cấu trúc

Classification một loại xe nổi bật/ảnh crop, đúng bốn nhãn xe máy, ô tô, xe tải, xe buýt. Demo hiển thị ảnh, nhãn và score; điểm dự đoán của một ảnh không được gọi là accuracy của hệ thống. Detection/đếm nhiều xe là mở rộng tùy chọn trong đề tài, không phải điều kiện bắt buộc cho classifier.

Pipeline dự kiến: dữ liệu nguồn bất biến → kiểm định → rà trùng/nhãn → quyết định và manifest → chia theo nhóm train/validation/test → loader/tiền xử lý → train/validation/chọn mô hình → test cuối → demo dùng cùng suy luận. Hợp đồng/mock và giao diện có thể chuẩn bị song song với dữ liệu; kết quả thật chỉ tích hợp sau khi có model và manifest tương ứng.

Repo dùng `src/vehicle_classifier/` cho logic dùng chung, `scripts/` cho lệnh chạy, `app/` cho demo, `configs/` cho cấu hình, `tests/` cho kiểm thử nhỏ và `docs/` cho tài liệu tái tạo. Ảnh nguồn, ZIP, weights và artifacts lớn nằm ngoài Git; manifest/cấu hình/quyết định nhỏ được version hóa. Không có một cấu trúc thư mục bắt buộc chung cho mọi dự án; bố cục này phù hợp pipeline Python của nhóm và không cần dựng thêm hạ tầng phục vụ đồ án.

## Bao phủ yêu cầu

| Yêu cầu gốc | Việc phụ trách | Bằng chứng đã có hoặc phần còn thiếu |
| --- | --- | --- |
| PDF mục 1: nguồn/công cụ/quy trình dữ liệu, width × height, jpg/png, bốn lớp | Bước 01 — Kiểm kê nguồn và kiểm định ảnh Vehicle-10 (TV1) | `docs/DATA.md`, script kiểm cấu trúc/giải mã; 20.756 ứng viên được kiểm định, ba PNG mang đuôi JPG được ghi rõ. |
| PDF mục 1: ảnh minh chứng, chọn dữ liệu phù hợp | Bước 02 — Rà ảnh trùng, gần trùng và nhãn nghi vấn (Quân); Bước 03 — Chốt bốn nhãn, quy tắc chọn ảnh và ảnh minh chứng (TV1) | Có CSV/hash bốn ảnh và lệnh xuất; chính sách vẫn nháp, số giữ/loại/đổi chờ bảng rà. |
| PDF mục 1–2: train/validation/test | Bước 04 — Tạo manifest sạch và chia train/validation/test (TV1) | Có công cụ/schema/test chống rò rỉ; chưa có split thật được duyệt. 70/15/15 là đề xuất của nhóm, không phải tỉ lệ PDF bắt buộc. |
| PDF mục 1: resize/normalize, augmentation nếu cần | Bước 06 — Xây loader, resize, normalize và augmentation (Quân) | Chưa triển khai; tham số học từ dữ liệu chỉ tính trên train, augmentation chỉ train; validation/test/infer dùng cùng preprocessing xác định. |
| PDF mục 2: ít nhất một thuật toán/mô hình, lý do chọn, input/output, sơ đồ pipeline | Bước 05 — Chốt hợp đồng dự đoán chung cho Model và App (Thư); Bước 08 — Huấn luyện mô hình đầu tiên và viết suy luận (TV1) | Chưa có model chạy thật. Cần chọn kiến trúc/framework theo tài nguyên, ghi lý do và interface. |
| PDF mục 2 nếu deep learning: loss/accuracy, epoch, batch size, optimizer, learning rate | Bước 08 — Huấn luyện mô hình đầu tiên và viết suy luận (TV1) | Phải có config/log/đồ thị từ run thật; chưa có ở thời điểm đối chiếu. |
| PDF mục 4: app chọn ảnh hoặc camera, chạy pipeline, hiển thị ảnh và label/score | Bước 07 — Xây giao diện chọn ảnh và xem dự đoán; Bước 11 — Tích hợp và kiểm thử demo hoàn chỉnh (Thư) | Mock dùng phát triển; demo cuối phải dùng model thật. Camera không bắt buộc; web/desktop đều được PDF chấp nhận. |
| PDF mục 5: so sánh mô hình và preprocessing | Bước 09 — So sánh mô hình và cách tiền xử lý (Quân) | Chưa làm; ít nhất hai phương án là tiêu chí triển khai của nhóm để có so sánh, cùng split và chọn bằng validation. |
| PDF mục 5: Accuracy, Precision, Recall, F1; ảnh gốc/sau xử lý/dự đoán, phân tích lỗi/giới hạn | Bước 10 — Đánh giá test cuối và phân tích lỗi (Thư) | Chưa làm; cần bảng từng lớp/tổng hợp, số mẫu, confusion matrix và minh chứng từ run thật. |
| PDF mục 3: báo cáo ≥40 trang không tính phụ lục, tám mục, hình minh họa, pseudo-code/mô tả thuật toán, trích dẫn IEEE | Ngoài repo mã | Vẫn bắt buộc của học phần; mã/log/tài liệu kỹ thuật cung cấp bằng chứng, không thay thế báo cáo. |

PDF mục 1 cho phép nguồn gợi ý hoặc tự chọn/bổ sung, nên dùng Vehicle-10 bốn lớp phù hợp đề tài; nguồn gợi ý trong `detai.txt` phục vụ phát hiện ô tô, không dùng trực tiếp thay cho bộ classification bốn lớp. Không tự gộp `taxi`/`minibus`, không suy quyền ảnh hoặc nguồn gốc từng ảnh từ tên dataset. Nguồn gốc từng ảnh và khả năng dự đoán ngoài nguồn vẫn là giới hạn chưa xác minh.

## Đối chiếu thực hành từ tài liệu chính thức

- [scikit-learn: grouped/stratified cross-validation](https://scikit-learn.org/stable/modules/cross_validation.html#stratifiedgroupkfold): giữ một nhóm trong một split và cố gắng cân bằng lớp. Công cụ nhóm viết greedy cho ba tỉ lệ, không phải bản triển khai `StratifiedGroupKFold`; có thể lệch tỉ lệ hoặc báo lỗi khi nhóm khó chia, phải công bố số thực tế.
- [scikit-learn: preprocessing và rò rỉ dữ liệu](https://scikit-learn.org/stable/common_pitfalls.html): biến đổi cần nhất quán giữa train/test/infer; các tham số được học chỉ lấy từ train, test không dùng chọn mô hình. Luồng loader → validation → test khóa của nhóm tuân theo nguyên tắc này.
- [PyTorch: transfer learning cho phân loại ảnh](https://docs.pytorch.org/tutorials/beginner/transfer_learning_tutorial.html): tham khảo cho các bước transform, huấn luyện/validation và lưu mô hình. Đây là hướng có thể chọn khi dữ liệu/tài nguyên phù hợp; nhóm chưa chốt PyTorch hoặc kiến trúc cụ thể.

Đánh giá: hướng đi và backlog bao phủ yêu cầu phần mã; dự án còn thiếu loader, mô hình được train/đánh giá và demo thật để hoàn tất. Kiểm thử fixture xác nhận logic công cụ, không chứng minh dữ liệu sạch hoặc hiệu năng mô hình.
