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

Các cặp trùng byte được tìm bằng kích thước + CRC trong ZIP rồi xác nhận SHA-256 trên 12 file. Trong bốn lớp đề tài có 5 cặp trùng byte; 2 cặp `motorcycle` nằm ở cả train và validation. Mẫu 48 ảnh thuộc bốn lớp chính và `taxi`/`minibus` được PIL `verify()` thành công. Đây là **kiểm định cấu trúc và mẫu**, chưa phải kiểm tra toàn bộ nội dung ảnh.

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
2. Kiểm tra khả năng giải mã, width × height, ảnh quá nhỏ, ảnh sai định dạng hoặc nhãn, ảnh trùng/gần trùng trên **20.756 ảnh ứng viên**. Lưu bảng lỗi, quyết định giữ/loại/sửa và người rà.
3. Tạo manifest từ ảnh đã rà duyệt, có đường dẫn tương đối, nguồn, nhãn gốc, nhãn mới, split và nhóm liên quan. Chỉ tạo train/validation/test sau khi xử lý trùng; tỉ lệ mục tiêu đề xuất 70/15/15 và phải công bố tỉ lệ thực tế.
4. Không suy ra hai ảnh cùng cảnh chỉ từ tiền tố số của tên file: đã xem các cặp cùng tiền tố nhưng là các xe khác nhau. Kiểm tra trùng theo nội dung và bằng chứng nguồn/cảnh.
5. Chỉ augmentation trên train. Test dùng cho đánh giá cuối, không dùng để chỉnh mô hình.

Lệnh `python scripts/check_source.py --root Vehicle-10/vehicle-10` cho phép các thành viên kiểm lại cấu trúc metadata và file sau khi tự chuẩn bị dữ liệu.
