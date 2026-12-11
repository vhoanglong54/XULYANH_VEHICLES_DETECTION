# Tạo manifest và chia tập từ quyết định đã review

Thuộc **Bước 04 [TV1]: Tạo manifest sạch và chia train/validation/test**. Công cụ đã có thể kiểm thử bằng fixture; chưa có manifest thật được duyệt vì còn chờ Bước 02 của Quân (TV2) và chính sách Bước 03 được người dùng duyệt cùng PR. Mapping nhãn trong `labels.py` vẫn là đề xuất của Bước 03.

## Chuẩn bị danh sách chờ duyệt

Cài package/test bằng `python -m pip install -e . pytest`, rồi chạy:

```powershell
python -m scripts.build_manifest prepare --root Vehicle-10/vehicle-10 --out data/interim/reviewed_inventory.csv
```

Lệnh chỉ đọc metadata, tạo một hàng cho mỗi ảnh ứng viên của bốn lớp, tất cả mang `review_status=pending`, `decision=needs_review`. Lệnh không đọc pixel, không tự xác nhận nhãn và không ghi đè bảng quyết định đã tồn tại. File trung gian được Git bỏ qua.

Sau Bước 02/03, TV1 đối chiếu bảng rà của TV2 và chính sách được duyệt để điền CSV. Mỗi hàng cần các cột:

| Cột | Quy tắc |
| --- | --- |
| `path,source_split,original_label` | Giữ nguyên metadata nguồn, path tương đối dạng `car/example.jpg`; có đủ mọi ứng viên, kể cả ảnh bị loại. |
| `label` | Mã cuối thuộc `motorcycle,car,truck,bus`; ảnh relabel vẫn giữ `original_label`. |
| `decision,reason` | `keep`, `exclude` hoặc `relabel`; loại/đổi nhãn phải có lý do. |
| `group_id` | Cùng nội dung/cảnh dùng cùng nhóm; ảnh riêng có nhóm riêng. Do bảng rà xác nhận, không suy từ tiền tố tên file. |
| `sha256` | Hash file gốc tại thời điểm quyết định cho ảnh giữ lại; công cụ đối chiếu khi build/validate. |
| `reviewer,review_reference,review_status` | Tài khoản reviewer, URL review/commit chính sách và `approved`. Ghi người dùng hoặc người kiểm tra được chỉ định; không tự tạo xác nhận. |

`approved` ghi nhận quyết định chọn ảnh dựa trên phạm vi rà/chính sách đã duyệt; không đồng nghĩa người đó đã xem thủ công mọi ảnh. Phạm vi xem thủ công phải ghi trong Bước 02. Công cụ kiểm bản ghi, không xác thực được người review qua GitHub; bằng chứng PR vẫn là nguồn xác nhận. Các ảnh không có ngoại lệ chỉ được mặc định giữ khi chính sách nhóm đã duyệt cho phép điều đó.

## Build và validate

```powershell
python -m scripts.build_manifest build --root Vehicle-10/vehicle-10 --inventory data/interim/reviewed_inventory.csv --out data/processed/v1 --ratios 0.70 0.15 0.15 --seed 2026
python -m scripts.build_manifest validate --root Vehicle-10/vehicle-10 --directory data/processed/v1
python -m pytest -q
```

Tỉ lệ 70/15/15 và seed 2026 là cấu hình đề xuất, phải được người dùng duyệt cùng PR trước khi tạo tập thật. Công cụ giữ nguyên nhóm rồi chọn split nhằm cân bằng số ảnh theo lớp; hỗ trợ nhóm cùng cảnh chứa nhiều lớp, yêu cầu mỗi lớp có ít nhất ba nhóm độc lập và hiện diện trong cả ba split. Phép chọn là heuristic xác định theo seed, không bảo đảm tỉ lệ chính xác hoặc tìm được mọi cách chia khả thi; gặp cấu trúc nhóm khó thì báo lỗi để rà lại. Không tách nhóm nhằm ép tỉ lệ.

Đầu ra gồm `manifest.csv` (path, nguồn, split nguồn, nhãn gốc/cuối, ID, nhóm, hash ảnh, split mới) và `summary.json` (cấu hình, số lượng theo lớp/split, tỉ lệ thực tế, checksum bảng đầu vào/manifest/tập test). Validator kiểm path/metadata, hash ảnh, nhãn và ID, giao nhau theo path/nhóm/hash, số lượng và tỉ lệ thực tế khớp manifest, checksum bản manifest đã khóa. Gần trùng chưa được nhóm đúng ở Bước 02 vẫn có thể bị bỏ sót: validator không thay thế bước rà nội dung.

Thư mục đầu ra phải mới và nằm ngoài nguồn; công cụ từ chối ghi đè để bảo vệ split test đã khóa. Sau khi người dùng duyệt, commit manifest và summary (ảnh không commit), ghi commit và `test_manifest_sha256` vào các run sau. Không tạo phiên bản split khác để chọn kết quả test tốt hơn. Dừng việc huấn luyện nếu input còn pending, thiếu evidence hoặc hash ảnh đã đổi.
