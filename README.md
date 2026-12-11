# Phân loại phương tiện giao thông từ ảnh

Đồ án môn Xử lý ảnh số, đề tài 20. Bài toán chính là **classification một loại xe nổi bật trong ảnh** với đúng bốn nhãn: **xe máy, ô tô, xe tải, xe buýt**. Chức năng đếm nhiều xe chỉ là hướng mở rộng và cần một bài toán detection riêng.

Hai tài liệu gốc của đề tài là [`detai.txt`](detai.txt) và [`YeuCau_DoAn_XuLyAnh.pdf`](YeuCau_DoAn_XuLyAnh.pdf). [Kế hoạch và bảng đối chiếu yêu cầu](docs/PROJECT_PLAN.md) liệt kê từng đầu việc, sản phẩm và trạng thái. [Ghi chú dữ liệu](docs/DATA.md) phân biệt kết quả đã kiểm tra với việc còn phải xác minh.

Bố cục repo dựa trên quy ước [Cookiecutter Data Science](https://cookiecutter-data-science.drivendata.org/): tách dữ liệu nguồn, dữ liệu trung gian, dữ liệu đã xử lý, mã nguồn, mô hình và báo cáo. Các thư mục được điều chỉnh theo đúng yêu cầu PDF và quy mô đồ án này.

## Trạng thái

- Đã kiểm định cấu trúc nguồn và giải mã 20.756 ảnh ứng viên thuộc bốn lớp; xem `docs/DATA.md`.
- Đã dựng cấu trúc repo và một lệnh kiểm tra metadata nguồn có thể chạy lại.
- Chưa chốt manifest bốn nhãn, train/validation/test, mô hình, demo hoặc báo cáo.

## Bắt đầu trên máy thành viên

1. Cài Python 3.10 trở lên.
2. Tự tải Vehicle-10 từ liên kết trong [repo tác giả](https://github.com/yjzhai-cs/Vehicle-10), giải nén dữ liệu vào `Vehicle-10/vehicle-10/` ở thư mục gốc repo này, hoặc đặt ở vị trí riêng và truyền `--root` khi kiểm tra. Ảnh nguồn và ZIP không được đưa vào Git.
3. Kiểm tra cấu trúc dữ liệu và giải mã bốn lớp ứng viên:

   ```powershell
   python scripts/check_source.py --root Vehicle-10/vehicle-10
   python -m scripts.audit_vehicle10 --root Vehicle-10/vehicle-10 --out runs/data-audit --min-side 32
   ```

Lệnh đầu kiểm tra metadata và đường dẫn; lệnh sau giải mã ảnh, đo kích thước và kiểm định dạng thật. Lệnh kiểm định trả mã 1 nếu có ảnh cần review, gồm ba file PNG mang đuôi JPG trong bản dữ liệu đã kiểm. Các lệnh này chưa rà nhãn bằng mắt. Cấu hình đường dẫn mẫu nằm ở `configs/data.example.toml`; mỗi thành viên có thể tạo `configs/data.local.toml` cho máy mình.

## Bố cục repo

| Đường dẫn | Vai trò |
| --- | --- |
| `configs/` | Cấu hình dữ liệu và, ở giai đoạn huấn luyện, cấu hình từng thí nghiệm. |
| `data/raw/` | Quy ước dữ liệu gốc bất biến; ảnh Vehicle-10 hiện đặt ở `Vehicle-10/vehicle-10/` và được bỏ qua bởi Git. |
| `data/interim/` | Thống kê, danh sách lỗi, ảnh trùng và quyết định rà nhãn trong quá trình chuẩn bị. |
| `data/processed/` | Manifest đã rà duyệt, mapping bốn nhãn và chia train/validation/test. |
| `src/vehicle_classifier/` | Mã dùng chung: nạp dữ liệu, biến đổi ảnh, mô hình, train, đánh giá và suy luận. |
| `scripts/` | Các lệnh chạy từ dòng lệnh; hiện có `check_source.py`. |
| `app/` | Demo tải/chụp ảnh và dự đoán bằng cùng pipeline suy luận. |
| `tests/` | Kiểm tra mapping nhãn, chia tập và suy luận khi các phần đó được xây. |
| `runs/`, `models/` | Nhật ký thí nghiệm và mô hình đã huấn luyện; file lớn không đưa lên Git. |
| `reports/` | Báo cáo, bảng và hình phục vụ yêu cầu PDF. |
| `docs/` | Kế hoạch, dữ liệu và hướng dẫn cộng tác. |

## Cách cộng tác

Đọc [`CONTRIBUTING.md`](CONTRIBUTING.md) trước khi nhận việc. [GitHub Issues](https://github.com/vhoanglong54/XULYANH_VEHICLES_DETECTION/issues) là nơi giao task và ghi tiêu chí hoàn thành; mỗi thay đổi của repo đi qua branch, Pull Request, kiểm thử và review trước khi vào `main`. `docs/PROJECT_PLAN.md` đối chiếu yêu cầu đồ án, còn trạng thái task nằm trong Issues/Project. Mọi quyết định thay nhãn, loại ảnh hoặc đổi split phải được ghi lại trong manifest/bảng rà soát và cập nhật tài liệu dữ liệu. Không sửa ảnh nguồn trực tiếp.
