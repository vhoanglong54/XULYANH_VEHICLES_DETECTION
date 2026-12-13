# Nguồn và trạng thái dữ liệu

Tài liệu này ghi nhận kết quả kiểm tra thực tế để cả nhóm dùng cùng một điểm xuất phát. Nguồn yêu cầu ưu tiên là `detai.txt` và `YeuCau_DoAn_XuLyAnh.pdf`.

## Nguồn

- `detai.txt` gợi ý Kaggle `sshikamaru/car-object-detection`. Nguồn đó phục vụ phát hiện ô tô, không có đủ nhãn bốn loại xe để dùng trực tiếp cho classification của đề tài. `archive.zip` và `archive/data/` từng được nhắc trong checkpoint cũ nhưng không hiện diện trong workspace khi kiểm tra ngày 2026-12-11.
- Dữ liệu hiện có là [Vehicle-10](https://github.com/yjzhai-cs/Vehicle-10): `vehicle-10.zip` và bản giải nén `Vehicle-10/vehicle-10/`. Theo README tác giả, ảnh được tổng hợp/lọc từ hai nguồn Kaggle và cuộc thi TAU; nhóm chưa kiểm chứng nguồn gốc từng ảnh.
- PDF cho phép dùng dữ liệu gợi ý hoặc tự chọn/bổ sung từ Kaggle, HuggingFace, GitHub hoặc tự thu thập; báo cáo phải nêu nguồn, công cụ và quy trình chọn/bổ sung.

## Kết quả đã kiểm tra trực tiếp ngày 2026-12-11

| Mục | Kết quả |
| --- | ---: |
| Metadata train | 28.804 path |
| Metadata validation | 7.202 path |
| Tổng ảnh trên đĩa và trong ZIP | 36.006 |
| Đường dẫn thiếu/dư khi so metadata, đĩa và ZIP | 0 |
| File rỗng / kích thước khác ZIP | 0 / 0 |
| Ảnh JPG / JPEG / PNG, không phân biệt chữ hoa | 35.976 / 17 / 13 |
| Path giao nhau giữa train và validation | 0 |
| Cặp ảnh trùng byte trên 10 lớp / qua hai split | 6 / 3 |

Các cặp trùng byte được tìm bằng kích thước + CRC trong ZIP rồi xác nhận SHA-256 trên 12 file. Trong bốn lớp đề tài có 5 cặp trùng byte; 2 cặp `motorcycle` nằm ở cả train và validation. Mẫu 48 ảnh thuộc bốn lớp chính và `taxi`/`minibus` được PIL `verify()` thành công. Đây là kiểm định cấu trúc và mẫu ban đầu; kết quả giải mã toàn bộ bốn lớp nằm ở phần dưới.

## Bốn lớp ứng viên

| Nhãn project đề xuất | Thư mục Vehicle-10 | Train gốc | Validation gốc | Tổng |
| --- | --- | ---: | ---: | ---: |
| Xe máy | `motorcycle` | 3.550 | 888 | 4.438 |
| Ô tô | `car` | 6.832 | 1.708 | 8.540 |
| Xe tải | `truck` | 2.971 | 743 | 3.714 |
| Xe buýt | `bus` | 3.251 | 813 | 4.064 |
| **Tổng** | | **16.604** | **4.152** | **20.756** |

Đây là **số ảnh ứng viên trước rà nhãn và xử lý trùng**, không phải số ảnh sạch cuối cùng. Vehicle-10 không có test độc lập. Đoạn giới thiệu README ghi 30.006 ảnh; bảng lớp, metadata và file thực tế cộng thành 36.006.

## Quy tắc hiện tại và việc còn phải làm

1. Giữ đúng bốn nhãn của đề tài. Chỉ chọn ứng viên từ bốn thư mục tương ứng; `taxi` và `minibus` chưa được gộp. Ảnh xem mẫu `minibus/003300_01.jpg` có vẻ là xe tải; `bus/001169_09.jpg` có vẻ là xe nhà lưu động. Đây là dấu hiệu cần rà soát, chưa đại diện cho cả lớp.
2. Đã kiểm tra khả năng giải mã, width × height và định dạng trên **20.756 ảnh ứng viên**. Tiếp theo rà nhãn, ảnh trùng/gần trùng; lưu quyết định giữ/loại/sửa và người rà.
3. Tạo manifest từ ảnh đã rà duyệt, có đường dẫn tương đối, nguồn, nhãn gốc, nhãn mới, split và nhóm liên quan. Chỉ tạo train/validation/test sau khi xử lý trùng; tỉ lệ mục tiêu đề xuất 70/15/15 và phải công bố tỉ lệ thực tế.
4. Không suy ra hai ảnh cùng cảnh chỉ từ tiền tố số của tên file: đã xem các cặp cùng tiền tố nhưng là các xe khác nhau. Kiểm tra trùng theo nội dung và bằng chứng nguồn/cảnh.
5. Chỉ augmentation trên train. Test dùng cho đánh giá cuối, không dùng để chỉnh mô hình.

Lệnh `python scripts/check_source.py --root Vehicle-10/vehicle-10` cho phép các thành viên kiểm lại cấu trúc metadata và file sau khi tự chuẩn bị dữ liệu.

## Kiểm định giải mã bốn lớp ngày 2026-12-11

Chạy `python -m scripts.audit_vehicle10 --root Vehicle-10/vehicle-10 --out runs/data-audit --min-side 32` với Pillow 12.0.0. Công cụ đọc `train_meta.json` và `valid_meta.json`, chỉ lấy `motorcycle/car/truck/bus`, dùng `Image.open()` và `load()` để giải mã toàn bộ pixel. Kích thước là kích thước file gốc, chưa xoay theo EXIF. Ngưỡng 32 px mỗi cạnh là ngưỡng rà soát tạm thời, chưa phải quyết định chọn ảnh cho mô hình.

| Lớp | Ứng viên | Giải mã | Đúng định dạng theo đuôi | Qua cả hai kiểm tra định dạng và kích thước | JPEG / PNG | Kích thước khác nhau | Kích thước phổ biến nhất |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| motorcycle | 4.438 | 4.438 | 4.438 | 4.438 | 4.434 / 4 | 3.052 | 192 × 192 (1.352) |
| car | 8.540 | 8.540 | 8.539 | 8.539 | 8.537 / 3 | 7.133 | 192 × 192 (1.023) |
| truck | 3.714 | 3.714 | 3.712 | 3.712 | 3.708 / 6 | 2.512 | 192 × 192 (1.107) |
| bus | 4.064 | 4.064 | 4.064 | 4.064 | 4.061 / 3 | 2.320 | 192 × 192 (1.671) |
| **Tổng** | **20.756** | **20.756** | **20.753** | **20.753** | **20.740 / 16** | | |

Khoảng chiều rộng / chiều cao (px): motorcycle 36–6.048 / 36–6.000; car 32–7.139 / 32–4.792; truck 35–5.478 / 34–3.698; bus 33–5.676 / 39–4.053. Hai khoảng của mỗi lớp được tính riêng, không đại diện cho một ảnh cụ thể.

Không có file thiếu, rỗng, không giải mã được hoặc dưới ngưỡng. Ba file dưới đây giải mã thành PNG dù mang đuôi `.jpg`; chúng tạm thời chưa qua cổng kiểm định định dạng:

| Split gốc | Đường dẫn tương đối | Định dạng thật |
| --- | --- | --- |
| train | `truck/e8a6241633597e1b7430e0cf5eb06222.jpg` | PNG |
| train | `truck/Image_15.jpg` | PNG |
| valid | `car/Image_84.jpg` | PNG |

Giữ nguyên dữ liệu nguồn. Ở task chính sách ảnh (#5), nhóm cần quyết định cho loader đọc theo nội dung thật hoặc tạo bản sao đã chuẩn hóa trong dữ liệu xử lý; không tự loại vĩnh viễn ba ảnh này. Kết quả đầy đủ tại `runs/data-audit/summary.json`, `issues.csv` và `dimensions.csv` (Git bỏ qua); chạy lại lệnh trên để tái tạo. Lệnh trả mã 1 vì ba trường hợp cần review, không phải vì giải mã thất bại. Kiểm định này chưa rà đúng nhãn, ảnh trùng/gần trùng hoặc tạo split test.
