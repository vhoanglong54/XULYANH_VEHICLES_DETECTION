# Thứ tự công việc kỹ thuật

Tên `Bước 01` đến `Bước 11` là thứ tự của backlog mã. Số `#` do GitHub cấp khi tạo Issue/PR, dùng để mở liên kết và không đổi theo thứ tự bước. Trạng thái hoàn thành, review và phụ thuộc mới nhất phải xem trong Issue/PR. Các việc đã đủ đầu vào có thể làm song song.

Phân công đã xác nhận: TV1 là `vhoanglong54`; TV2 là Quân (`quanpt090706`); TV3 là Thư (`UThuu`). Gán Issue bằng trường **Assignees**. Người dùng duyệt PR; chỉ mời góp ý kỹ thuật khi cần. Bàn giao gồm đầu ra, lệnh chạy/test và phần còn chờ trong chính Issue/PR; nhắc đúng tài khoản khi cần người đó hành động.

| Bước và tên việc | Issue | Phụ trách | Đầu vào để hoàn tất |
| --- | --- | --- | --- |
| 01 — Kiểm kê nguồn và kiểm định ảnh Vehicle-10 | [#3](https://github.com/vhoanglong54/XULYANH_VEHICLES_DETECTION/issues/3) | TV1 | — |
| 02 — Rà ảnh trùng, gần trùng và nhãn nghi vấn | [#4](https://github.com/vhoanglong54/XULYANH_VEHICLES_DETECTION/issues/4) | TV2 | 01 đã bàn giao trên branch; làm ngay |
| 03 — Chốt bốn nhãn, quy tắc chọn ảnh và ảnh minh chứng | [#5](https://github.com/vhoanglong54/XULYANH_VEHICLES_DETECTION/issues/5) | TV1 | 02 |
| 04 — Tạo manifest sạch và chia train/validation/test | [#6](https://github.com/vhoanglong54/XULYANH_VEHICLES_DETECTION/issues/6) | TV1 | 01, 02, 03 |
| 05 — Chốt hợp đồng dự đoán chung cho Model và App | [#11](https://github.com/vhoanglong54/XULYANH_VEHICLES_DETECTION/issues/11) | TV3 | 03 để chốt mapping; viết hợp đồng/mock ngay |
| 06 — Xây loader, resize, normalize và augmentation | [#7](https://github.com/vhoanglong54/XULYANH_VEHICLES_DETECTION/issues/7) | TV2 | Viết mã/fixture ngay từ schema; chờ 04 để chạy thật |
| 07 — Xây giao diện chọn ảnh và xem dự đoán | [#12](https://github.com/vhoanglong54/XULYANH_VEHICLES_DETECTION/issues/12) | TV3 | 05 |
| 08 — Huấn luyện mô hình đầu tiên và viết suy luận | [#8](https://github.com/vhoanglong54/XULYANH_VEHICLES_DETECTION/issues/8) | TV1 | 05, 06 |
| 09 — So sánh mô hình và cách tiền xử lý | [#9](https://github.com/vhoanglong54/XULYANH_VEHICLES_DETECTION/issues/9) | TV2 | 08 |
| 10 — Đánh giá test cuối và phân tích lỗi | [#10](https://github.com/vhoanglong54/XULYANH_VEHICLES_DETECTION/issues/10) | TV3 | 09 |
| 11 — Tích hợp và kiểm thử demo hoàn chỉnh | [#13](https://github.com/vhoanglong54/XULYANH_VEHICLES_DETECTION/issues/13) | TV3 | 07, 10 |

[Hạ tầng [TV1]: Dọn repo mã nguồn để nhóm cùng phát triển](https://github.com/vhoanglong54/XULYANH_VEHICLES_DETECTION/issues/19) là việc riêng để chuẩn bị môi trường cộng tác. Issue GitHub `#2` cũ đã bị xóa; **Bước 02** là Issue `#4` của TV2.

Quân bắt đầu Bước 02 từ nhánh kiểm định ảnh đã push; Thư chuẩn bị Bước 05 (hợp đồng/mock), sau đó phát triển giao diện theo mock. Dùng nhánh phụ thuộc để chuẩn bị song song, ghi base branch trong PR và đồng bộ về main trước merge; dữ liệu thật/split cuối vẫn chờ kết quả rà.

GitHub **Blocked by** biểu diễn chặn thực tế của công việc. Không dùng nó chỉ để ghi thứ tự tham khảo nếu thành viên đã có đầu vào hoặc có thể bắt đầu phần được giao bằng mock. Bước 02, Bước 05 và Bước 06 đã bỏ quan hệ chặn lúc bắt đầu, gắn `status:ready`; các điều kiện chốt cuối vẫn ghi rõ trong Issue và bảng này. Quân ưu tiên Bước 02, sau đó viết loader/fixture từ schema đã có; chạy loader trên dữ liệu thật còn chờ Bước 04. Bước 09/10/11 vẫn cần model/kết quả thật để hoàn tất; có thể chuẩn bị script trước nhưng chưa coi là kết quả chạy thật.
