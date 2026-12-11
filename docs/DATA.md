# Dữ liệu Vehicle-10

Nguồn: [Vehicle-10](https://github.com/yjzhai-cs/Vehicle-10). Tác giả công bố dữ liệu tổng hợp từ hai nguồn Kaggle và cuộc thi TAU; nguồn gốc từng ảnh chưa được kiểm chứng. Bản cục bộ gồm vehicle-10.zip và Vehicle-10/vehicle-10/.

## Kiểm kê ngày 2026-12-11

| Mục | Kết quả |
| --- | ---: |
| Ảnh trong ZIP và bản giải nén | 36.006 |
| Path metadata train/validation | 28.804 / 7.202 |
| Path thiếu/dư, file rỗng, kích thước khác ZIP | 0 |
| JPG / JPEG / PNG | 35.976 / 17 / 13 |
| Path trùng giữa train và validation | 0 |
| Cặp trùng byte trên 10 lớp / qua hai split | 6 / 3 |

Các cặp trùng được lọc bằng kích thước và CRC trong ZIP, rồi xác nhận SHA-256 trên 12 file. PIL verify thành công với mẫu 48 ảnh thuộc motorcycle, car, truck, bus, taxi và minibus. Chưa giải mã toàn bộ 36.006 ảnh, kiểm CRC toàn ZIP hoặc rà nhãn toàn tập.

## Bốn lớp ứng viên

| Nhãn | Thư mục | Train gốc | Validation gốc | Tổng |
| --- | --- | ---: | ---: | ---: |
| Xe máy | motorcycle | 3.550 | 888 | 4.438 |
| Ô tô | car | 6.832 | 1.708 | 8.540 |
| Xe tải | truck | 2.971 | 743 | 3.714 |
| Xe buýt | bus | 3.251 | 813 | 4.064 |
| Tổng | | 16.604 | 4.152 | 20.756 |

Đây là số ảnh ứng viên trước lọc. Vehicle-10 không có test độc lập. Trong bốn lớp có 5 cặp trùng byte, gồm 2 cặp motorcycle nằm ở hai split gốc. README nguồn ghi 30.006 ảnh ở đoạn giới thiệu; metadata và file thực tế là 36.006.

## Quy tắc chưa chốt

- Chưa gộp taxi hoặc minibus vào bốn nhãn. Mẫu minibus/003300_01.jpg trông như xe tải; bus/001169_09.jpg trông như xe nhà lưu động. Đây chỉ là dấu hiệu từ mẫu, cần rà soát thêm.
- Không suy nhóm ảnh từ tiền tố tên file: một số ảnh cùng tiền tố đã xem là xe khác nhau.
- Kiểm ảnh lỗi, kích thước, nhãn và trùng/gần trùng trước khi tạo manifest. Giữ dữ liệu gốc bất biến; quyết định giữ/loại/sửa nhãn phải có bằng chứng.
- Tạo train/validation/test sau xử lý trùng. Khóa test cho đánh giá cuối; augmentation chỉ trên train.

Chạy lại kiểm tra cấu trúc: python scripts/check_source.py --root Vehicle-10/vehicle-10.
