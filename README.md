# Vehicle classifier

Phân loại loại xe nổi bật trong ảnh thành đúng bốn nhãn: xe máy, ô tô, xe tải, xe buýt. Đầu vào là ảnh hoặc ảnh crop chứa xe; đếm nhiều xe không thuộc pipeline phân loại hiện tại.

Yêu cầu gốc: [đề tài](detai.txt) và [PDF học phần](YeuCau_DoAn_XuLyAnh.pdf). [Bản đồ 11 bước](docs/TASK_ORDER.md) nối tên việc, người phụ trách, phụ thuộc và GitHub Issue; trạng thái mới nhất nằm trong các Issue/PR.

Xem [đối chiếu yêu cầu và hướng triển khai](docs/REQUIREMENTS_CHECK.md), [vị trí mã TV1 trên từng nhánh](docs/TV1_CODE_MAP.md).

## Thiết lập

- Python 3.10 trở lên.
- Tự chuẩn bị Vehicle-10 từ [nguồn tác giả](https://github.com/yjzhai-cs/Vehicle-10). Đặt dữ liệu tại Vehicle-10/vehicle-10/ hoặc truyền đường dẫn riêng qua --root. Không commit ảnh, ZIP hoặc model weights.

~~~powershell
python -m pip install -e .
python -m pip install pytest
python scripts/check_source.py --root Vehicle-10/vehicle-10
python -m scripts.audit_vehicle10 --root Vehicle-10/vehicle-10 --out runs/data-audit --min-side 32
python -m pytest -q
~~~

Script kiểm tra metadata, đường dẫn, kích thước và giải mã toàn bộ bốn lớp ứng viên. Lệnh kiểm định trả mã 1 khi còn trường hợp cần rà; ba ảnh PNG mang đuôi JPG được giữ nguyên nguồn và bàn giao cho nhóm duyệt. Kết quả và giới hạn nằm trong [docs/DATA.md](docs/DATA.md); [hướng dẫn rà dữ liệu cho TV2](docs/DATA_REVIEW_GUIDE.md) mô tả đầu ra của bước rà trùng và nhãn. Cấu hình đường dẫn mẫu: configs/data.example.toml.

## Cấu trúc

| Đường dẫn | Nội dung |
| --- | --- |
| src/vehicle_classifier/ | Loader, tiền xử lý, mô hình, đánh giá và suy luận |
| scripts/ | Lệnh chạy từ dòng lệnh |
| app/ | Giao diện demo |
| configs/ | Cấu hình dùng chung và mẫu cấu hình cục bộ |
| data/ | Dữ liệu gốc, trung gian và manifest; ảnh không đưa vào Git |
| tests/ | Kiểm thử không phụ thuộc dataset lớn |
| models/, runs/ | Trọng số và kết quả chạy cục bộ; file sinh được Git bỏ qua |
| docs/ | Tài liệu kỹ thuật cần để triển khai và tái tạo |

Hiện repo có khung mã, script kiểm tra nguồn và CI. Loader, mô hình, demo và manifest bốn nhãn nằm trong các Issues chưa hoàn thành. Quy trình branch, PR và review: [CONTRIBUTING.md](CONTRIBUTING.md).
