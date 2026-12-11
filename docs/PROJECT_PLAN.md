# Kế hoạch và đối chiếu yêu cầu đồ án

Nguồn quy định: `YeuCau_DoAn_XuLyAnh.pdf` (3 trang) và đề tài 20 trong `detai.txt`. PDF và `detai.txt` có ưu tiên khi tài liệu khác mâu thuẫn. Bài toán bắt buộc của đề tài là **classification bốn loại xe: xe máy, ô tô, xe tải, xe buýt**. Đếm từng loại xe trong khung hình là mở rộng tùy chọn, cần detection riêng.

Các cột “Trạng thái” bên dưới là **snapshot khi dựng kế hoạch**, không phải bảng tiến độ sống. GitHub Issues/Project là nơi giao việc và cập nhật tiến độ; tài liệu này giữ ma trận yêu cầu để không bỏ sót nội dung PDF.

## Thứ tự triển khai

| Giai đoạn | Việc làm và điều kiện hoàn thành | Sản phẩm trong repo | Trạng thái |
| --- | --- | --- | --- |
| 0. Khung repo | Tạo cấu trúc, hướng dẫn nhóm, quy tắc Git và cấu hình mẫu. | `README.md`, `CONTRIBUTING.md`, `.gitignore`, `configs/`, `src/`, `docs/` | Đã dựng |
| 1. Kiểm định dữ liệu | Kiểm ảnh, định dạng, kích thước, nhãn, ảnh trùng/gần trùng; lưu quyết định rà soát. | `data/interim/`, mã kiểm định trong `src/vehicle_classifier/data/` | Cấu trúc nguồn đã kiểm; chất lượng còn chờ |
| 2. Bộ bốn nhãn | Chốt quy tắc giữ/loại ảnh, mapping ID, manifest và train/val/test không rò rỉ. | `data/processed/`, `configs/`, kiểm tra trong `tests/` | Chưa làm |
| 3. Pipeline và mô hình | Xây Dataset, preprocessing, mô hình; giải thích lựa chọn, input/output và sơ đồ. | `src/vehicle_classifier/`, `reports/figures/` | Chưa làm |
| 4. Thí nghiệm | Train, lưu siêu tham số, seed, loss/accuracy; so sánh mô hình và cách tiền xử lý trên cùng split. | `runs/`, `reports/tables/`, `reports/figures/` | Chưa làm |
| 5. Đánh giá cuối | Đánh giá test độc lập, chỉ số từng lớp, ma trận nhầm lẫn, ảnh đúng/sai và phân tích lỗi. | `reports/tables/`, `reports/figures/` | Chưa làm |
| 6. Demo | Chọn ảnh từ máy hoặc camera, chạy toàn pipeline, hiện ảnh, nhãn và điểm dự đoán. | `app/`, mã suy luận dùng chung | Chưa làm |
| 7. Báo cáo | Viết đủ tám phần, tối thiểu 40 trang ngoài phụ lục, hình, thuật toán và tham khảo IEEE. | `reports/` | Chưa làm |

## Danh sách task trên GitHub

[Issues của repo](https://github.com/vhoanglong54/XULYANH_VEHICLES_DETECTION/issues) là nơi ghi owner, reviewer, tiêu chí nghiệm thu và trạng thái hiện tại. Bảng này chỉ là chỉ mục theo thứ tự phụ thuộc; gán thành viên cụ thể sau khi hai tài khoản còn lại được mời vào repo.

| Thứ tự | Vai trò chính | Issues | Điều kiện chuyển bước |
| --- | --- | --- | --- |
| 0. Cộng tác | Chủ repo | [#1 Khung repo/CI](https://github.com/vhoanglong54/XULYANH_VEHICLES_DETECTION/issues/1), [#2 Mời thành viên](https://github.com/vhoanglong54/XULYANH_VEHICLES_DETECTION/issues/2), [#18 Project board](https://github.com/vhoanglong54/XULYANH_VEHICLES_DETECTION/issues/18) | Có `main`, CI và người review khả dụng; Project board cần quyền GitHub riêng. |
| 1. Dữ liệu | Data Pipeline | [#3 Kiểm kê ảnh](https://github.com/vhoanglong54/XULYANH_VEHICLES_DETECTION/issues/3), [#4 Trùng/nhãn](https://github.com/vhoanglong54/XULYANH_VEHICLES_DETECTION/issues/4), [#5 Ontology](https://github.com/vhoanglong54/XULYANH_VEHICLES_DETECTION/issues/5), [#6 Manifest/split](https://github.com/vhoanglong54/XULYANH_VEHICLES_DETECTION/issues/6) | Bốn nhãn và test độc lập được review; không rò rỉ ảnh/nhóm trùng. |
| 2. Mô hình | AI / Model | [#7 Loader/tiền xử lý](https://github.com/vhoanglong54/XULYANH_VEHICLES_DETECTION/issues/7), [#8 Baseline](https://github.com/vhoanglong54/XULYANH_VEHICLES_DETECTION/issues/8), [#9 So sánh](https://github.com/vhoanglong54/XULYANH_VEHICLES_DETECTION/issues/9), [#10 Đánh giá cuối](https://github.com/vhoanglong54/XULYANH_VEHICLES_DETECTION/issues/10) | Huấn luyện trên manifest đã duyệt; chọn mô hình bằng validation, test chỉ đánh giá cuối. |
| 3. Ứng dụng | Application | [#11 Interface suy luận](https://github.com/vhoanglong54/XULYANH_VEHICLES_DETECTION/issues/11), [#12 Giao diện](https://github.com/vhoanglong54/XULYANH_VEHICLES_DETECTION/issues/12), [#13 Demo end-to-end](https://github.com/vhoanglong54/XULYANH_VEHICLES_DETECTION/issues/13) | UI có thể dựng bằng dữ liệu mẫu sớm; tích hợp thật sau baseline. |
| 4. Báo cáo | Chia theo chuyên môn | [#14 Dataset](https://github.com/vhoanglong54/XULYANH_VEHICLES_DETECTION/issues/14), [#15 Phương pháp](https://github.com/vhoanglong54/XULYANH_VEHICLES_DETECTION/issues/15), [#16 Kết quả](https://github.com/vhoanglong54/XULYANH_VEHICLES_DETECTION/issues/16), [#17 Bản cuối](https://github.com/vhoanglong54/XULYANH_VEHICLES_DETECTION/issues/17) | Số liệu/hình khớp kết quả thật; đủ tám phần, 40 trang và IEEE. |

## Checklist theo PDF và đề tài

| Yêu cầu gốc | Cách chứng minh/sản phẩm phải có | Trạng thái |
| --- | --- | --- |
| Dataset ảnh thực tế đúng đề tài | Ảnh nguồn, mô tả bốn loại xe và ảnh ví dụ trong báo cáo. | Có nguồn; ảnh ví dụ/báo cáo chưa làm |
| Nguồn từ Kaggle, HuggingFace, GitHub hoặc tự thu thập; nêu công cụ/quy trình | Dẫn Vehicle-10 trên GitHub, mô tả tải, chọn bốn lớp, lọc và ghi nguồn/giới hạn kiểm chứng. | Nguồn đã xác định; quy trình cuối chưa chốt |
| Kích thước ảnh width × height, định dạng JPG/PNG | Thống kê toàn bộ ảnh dùng cuối cùng và biểu đồ/bảng trong báo cáo. | Mới có đếm định dạng toàn nguồn; kích thước chưa thống kê toàn tập |
| Số lớp và ý nghĩa từng lớp | `classes.json`, quy tắc gán nhãn, ví dụ minh họa từng lớp. | Đã xác định bốn nhãn; mapping cuối chưa tạo |
| Tỉ lệ train–validation–test | Manifest và bảng số lượng/tỉ lệ theo lớp; test độc lập. | Chưa làm |
| Minh chứng hình ảnh dataset | Hình mẫu từng lớp, nguồn, trước/sau tiền xử lý. | Chưa làm |
| Resize, normalize, augmentation nếu cần | Mã biến đổi ảnh, cấu hình, giải thích; augmentation chỉ train. | Chưa làm |
| Ít nhất một pipeline/mô hình chính | Mã nạp ảnh → tiền xử lý → mô hình → nhãn/score; chạy được. | Chưa làm |
| Lý do chọn mô hình, input–output, sơ đồ pipeline | Mục phương pháp trong báo cáo và sơ đồ ở `reports/figures/`. | Chưa làm |
| Nếu dùng deep learning: train/val/test, loss và accuracy | Nhật ký từng epoch, biểu đồ train/validation và kết quả test. | Chưa làm |
| Epoch, batch size, optimizer, learning rate | File cấu hình từng run và bảng siêu tham số báo cáo. | Chưa làm |
| Demo chạy được; ảnh từ máy **hoặc** camera | Ứng dụng trong `app/` với một đường đầu vào hoạt động; camera là lựa chọn bổ sung. | Chưa làm |
| Demo chạy toàn pipeline, hiện ảnh kết quả và label/score | Dùng cùng mã suy luận của mô hình cuối; hiển thị ảnh và điểm tin cậy. | Chưa làm |
| Classification: Accuracy, Precision, Recall, F1 | Kết quả test theo từng lớp, macro/weighted và ma trận nhầm lẫn. | Chưa làm |
| Bảng so sánh **mô hình** và **preprocessing** | Thí nghiệm có cùng split/seed và bảng số liệu tương ứng. | Chưa làm |
| Ảnh gốc và ảnh sau xử lý/dự đoán | Hình ví dụ đúng/sai và mô tả trong báo cáo. | Chưa làm |
| Vì sao tốt/xấu, lỗi thường gặp, giới hạn dữ liệu, hướng cải thiện | Phân tích lỗi, lớp dễ nhầm, ảnh ngoài nguồn và giới hạn nhãn. | Chưa làm |
| Báo cáo đủ 8 phần, ít nhất 40 trang ngoài phụ lục | Bản cuối trong `reports/`, theo định dạng trường. | Chưa làm |
| Hình quá trình xử lý, pseudo-code hoặc mô tả thuật toán | Hình pipeline và mục thuật toán trong báo cáo. | Chưa làm |
| Tài liệu tham khảo IEEE, không sao chép thiếu trích dẫn | Danh mục IEEE và trích dẫn ngay tại nội dung/hình/bảng. | Chưa làm |

Tám phần báo cáo theo PDF: (1) Giới thiệu; (2) Tổng quan lý thuyết xử lý ảnh; (3) Bài toán và dataset; (4) Phương pháp/mô hình; (5) Thí nghiệm, kết quả, so sánh; (6) Demo; (7) Kết luận và hướng phát triển; (8) Tài liệu tham khảo IEEE. Quy định canh lề/định dạng cụ thể của trường cần được nhóm cung cấp khi viết báo cáo nếu PDF hiện có không nêu chi tiết.
