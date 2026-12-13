# Hướng dẫn TV2 rà ảnh trùng và nhãn nghi vấn

Tài liệu bàn giao cho [Bước 02 [TV2]: Rà ảnh trùng, gần trùng và nhãn nghi vấn](https://github.com/vhoanglong54/XULYANH_VEHICLES_DETECTION/issues/4). Quân (TV2) viết mã, tạo bảng quyết định và PR; người dùng duyệt PR, TV1 hỗ trợ đối chiếu kỹ thuật. Kết quả được [Bước 03 [TV1]: Chốt bốn nhãn, quy tắc chọn ảnh và ảnh minh chứng](https://github.com/vhoanglong54/XULYANH_VEHICLES_DETECTION/issues/5) và [Bước 04 [TV1]: Tạo manifest sạch và chia train/validation/test](https://github.com/vhoanglong54/XULYANH_VEHICLES_DETECTION/issues/6) dùng tiếp. Tài liệu này là quy trình rà, chưa phải quyết định loại hoặc đổi nhãn cho một ảnh cụ thể.

## Đầu vào và chuẩn bị

1. Dùng dữ liệu Vehicle-10 do từng thành viên tự chuẩn bị tại `Vehicle-10/vehicle-10/`. Không tải lại, chỉnh hoặc commit ảnh/ZIP. Đọc `train_meta.json` và `valid_meta.json`; bốn thư mục ứng viên là `motorcycle`, `car`, `truck`, `bus`. `taxi` và `minibus` chưa được gộp. Hai split nguồn chỉ là metadata nguồn, không phải split cuối của đồ án.
2. Xem [kết quả kiểm kê](DATA.md). Bước kiểm định giải mã nằm ở [PR của Bước 01](https://github.com/vhoanglong54/XULYANH_VEHICLES_DETECTION/pull/21), chưa vào `main` khi viết tài liệu này. Sau khi có mã ở branch làm việc, chạy `python scripts/check_source.py --root Vehicle-10/vehicle-10` và `python -m scripts.audit_vehicle10 --root Vehicle-10/vehicle-10 --out runs/data-audit --min-side 32`. Lệnh thứ hai trả mã 1 khi còn ảnh cần rà; hiện có ba PNG mang đuôi JPG, không phải lỗi giải mã. Ghi rõ commit mã và phiên bản thư viện của lần chạy.
3. Tạo branch riêng cho Issue Bước 02. Đặt mã tái chạy trong `scripts/` hoặc `src/vehicle_classifier/`, test fixture trong `tests/`, bảng quyết định nhỏ có reviewer trong `docs/`. Đặt hash trung gian, ảnh xem mẫu và báo cáo lớn ở `runs/data-audit/` (Git bỏ qua); PR phải ghi lệnh tái tạo và tóm tắt số liệu. Không chỉ bàn giao script hoặc CSV nằm trong `runs/` vì người review không thấy chúng trên Git.

## Rà trùng và nhóm ảnh

1. Lập danh sách duy nhất từ metadata cho bốn lớp, ghi `path` tương đối, lớp gốc và split nguồn. Kiểm tra tổng ứng viên 20.756 và đối chiếu cảnh báo giải mã; nếu số khác, dừng và giải thích nguyên nhân trước khi so sánh.
2. Tìm ảnh trùng byte bằng kích thước/CRC hoặc chỉ mục phù hợp để lọc ứng viên, rồi **xác nhận SHA-256 của nội dung file**. Kết quả sơ bộ trên dữ liệu cục bộ có năm cặp trùng byte trong bốn lớp, hai cặp nằm ở hai split nguồn. Đây là mốc đối chiếu, không thay cho phép chạy độc lập của TV2.
3. Tìm ứng viên gần trùng bằng thuật toán có công bố cách đọc ảnh, hướng EXIF, kích thước chuẩn hóa, loại hash, ngưỡng và thư viện. Phép rà sơ bộ cục bộ dùng pHash 64 bit, khoảng cách Hamming ≤ 6 và thu được 83 cặp ứng viên ngoài cặp trùng byte; 32 cặp khác lớp, 24 cặp qua split nguồn. Script và CSV sơ bộ chưa được review hoặc đưa vào Git. TV2 có thể dùng mốc này để kiểm tra nhưng phải đưa công cụ cuối vào PR. Ngưỡng chỉ để **mời rà trực quan**, không tự động loại, sửa nhãn hoặc kết luận cùng cảnh. Nêu giới hạn của phương pháp: ảnh cắt khác, góc chụp khác hoặc resize mạnh có thể bị bỏ sót.
4. Xem từng cặp ứng viên gần trùng, ưu tiên cặp khác lớp và cặp qua split nguồn. Ghi `same_content`, `same_scene`, `different` hoặc `uncertain` cùng lý do và đường dẫn bằng chứng; không kết luận từ tiền tố tên file. Các ảnh đã xác nhận cùng nội dung/cảnh nhận cùng `group_id` ổn định để Bước 04 không đặt ở hai split. Cặp `uncertain` chuyển reviewer, không âm thầm đưa vào manifest cuối.

## Rà nhãn và ảnh khó

- Kiểm mọi cặp trùng khác nhãn, ảnh nhiều loại xe, xe bị che/cắt nhiều, hình không rõ loại xe, ba ảnh PNG mang đuôi JPG và các trường hợp nghi sai nhãn. Lấy thêm mẫu theo từng lớp bằng seed/phương pháp được ghi lại; công bố số ảnh đã xem trực quan theo lớp. Không ghi “đã rà toàn bộ nhãn” nếu chỉ xem mẫu hoặc danh sách nghi vấn.
- Với mỗi ảnh cần quyết định, ghi `path`, `source_split`, `original_label`, `proposed_label`, `decision`, `reason`, `evidence`, `reviewer` và `review_status`. `decision` dùng `keep`, `exclude`, `relabel` hoặc `needs_review`; `proposed_label` phải để trống nếu chưa có kết luận. Không tự gộp `taxi`/`minibus` hoặc thay đổi bốn nhãn của đề tài. Ảnh loại/đổi nhãn cần người dùng xác nhận cùng PR trước khi Bước 03 chốt chính sách.
- Ba PNG đội đuôi JPG được giải mã thành công; giữ nguyên nguồn và ghi quyết định riêng cho từng path. Loader có thể đọc theo nội dung thật nếu chính sách được duyệt; không đổi đuôi file nguồn để “sửa” dữ liệu.

## Bảng bàn giao và kiểm tra

Đề xuất lưu hai bảng nhỏ được review trong `docs/data_review/` (chỉ các cặp/ảnh cần quyết định, không chép cả dataset):

| Bảng | Cột tối thiểu | Ý nghĩa |
| --- | --- | --- |
| `duplicate_pairs.csv` | `path_a,path_b,kind,metric,distance,review_decision,group_id,evidence,reviewer,review_status` | `kind` là `exact` hoặc `near`; khoảng cách rỗng cho cặp trùng byte. |
| `label_decisions.csv` | `path,source_split,original_label,proposed_label,decision,reason,evidence,reviewer,review_status` | Một hàng cho mỗi ngoại lệ hoặc ảnh đã thay đổi quyết định. |

Trường `reviewer` ghi người dùng hoặc người kiểm tra được chỉ định; quyết định dữ liệu có thể duyệt chung trong PR, không thêm một vòng ký riêng.

Script phải kiểm tra path tồn tại trong metadata, không trùng hàng, `group_id` nhất quán cho cặp đã xác nhận, nhãn chỉ thuộc bốn lớp, và mọi quyết định `exclude`/`relabel` có lý do cùng reviewer. Test dùng fixture ảnh nhỏ để chứng minh hash, nhóm, xuất CSV và trường hợp khác nhãn; không tải dataset trong CI. PR ghi tổng ứng viên, số cặp trùng byte/gần trùng đã xem, số ảnh nghi nhãn theo lớp, số `keep/exclude/relabel/needs_review`, giới hạn rà thủ công và lệnh chạy thật. Bước 03/04 chỉ sử dụng bảng đã review; số ảnh sạch và split cuối chưa được chốt ở bước này.
