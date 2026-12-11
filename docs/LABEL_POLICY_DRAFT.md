# Chính sách nhãn bốn lớp — bản nháp bàn giao #5

Trạng thái: **đề xuất, chưa chốt**. Issue #5 phụ thuộc kết quả rà ảnh trùng/nhãn của #4 và cần người dùng duyệt chính sách cùng PR; Quân/Thư có thể góp ý. File này không phải danh sách ảnh đã được duyệt để train.

## Nguồn và phạm vi

Yêu cầu gốc: `YeuCau_DoAn_XuLyAnh.pdf` mục 1 và `detai.txt` đề tài 20. Nhóm dùng bản Vehicle-10 do người dùng tự tải/giải nén; `scripts/check_source.py` kiểm cấu trúc. Công cụ giải mã bốn lớp `scripts/audit_vehicle10.py` hiện ở [PR #21](https://github.com/vhoanglong54/XULYANH_VEHICLES_DETECTION/pull/21), chưa vào `main`. [README tác giả](https://github.com/yjzhai-cs/Vehicle-10) ghi ảnh được tổng hợp và lọc từ hai bộ Kaggle cùng cuộc thi TAU; nguồn cụ thể của từng ảnh chưa được nhóm xác minh. Không có dữ liệu bổ sung được ghi nhận ở thời điểm lập bản nháp.

Chỉ bốn thư mục `motorcycle`, `car`, `truck`, `bus` là **ứng viên**. Không tự gộp `taxi` hoặc `minibus`. Metadata nguồn có split train/valid, nhưng đó không phải test độc lập của đồ án. Bản kiểm định #3 ghi 20.756 ảnh ứng viên: tất cả giải mã được, 20.753 ảnh đúng định dạng theo đuôi và đạt ngưỡng 32 px; ba ảnh còn lại là PNG mang đuôi JPG. Ngưỡng 32 px là cổng rà soát, chưa phải chính sách loại ảnh cuối.

## Mapping đề xuất

| ID đồ án | Mã | Tên hiển thị | ID Vehicle-10 |
| ---: | --- | --- | ---: |
| 0 | motorcycle | xe máy | 6 |
| 1 | car | ô tô | 3 |
| 2 | truck | xe tải | 9 |
| 3 | bus | xe buýt | 2 |

Mã trong `src/vehicle_classifier/labels.py` giữ mapping này để manifest, mô hình và demo dùng cùng thứ tự. Người dùng chốt thứ tự trước khi #6 tạo manifest và #11 chốt hợp đồng dự đoán.

## Quy tắc cần nhóm duyệt

1. Ảnh chỉ được giữ cho classification khi một loại xe nổi bật hoặc ảnh crop thể hiện rõ một loại; ảnh nhiều xe khác loại, thiếu phần nhận diện hoặc nhãn gây tranh cãi chuyển vào bảng rà #4. Không tự sửa nhãn từ tên thư mục.
2. Ảnh trùng byte/cùng cảnh phải được nhóm #4 xác nhận trước khi quyết định giữ một bản hay giữ theo nhóm; tuyệt đối không đưa cùng nhóm vào nhiều split.
3. Ba file `truck/e8a6241633597e1b7430e0cf5eb06222.jpg`, `truck/Image_15.jpg`, `car/Image_84.jpg` giải mã được bằng Pillow theo nội dung PNG. **Đề xuất** giữ làm ứng viên và để loader đọc theo nội dung thật; không đổi đuôi/sửa nguồn. Quyết định giữ/loại cuối cần người dùng duyệt dựa trên kết quả rà nhãn.
4. `taxi`/`minibus` không được gộp vào bốn lớp trong bản manifest này. Nếu muốn mở rộng tập ứng viên, nhóm phải rà và ra quyết định riêng.

Chưa có bảng quyết định được duyệt từ #4, nên **chưa thể công bố số ảnh giữ, loại hoặc đổi nhãn**. Người làm #5 sau #4 cần đối chiếu từng ngoại lệ, ghi path, nhãn gốc/nhãn cuối, lý do và reviewer; chạy validator rồi mới chốt số lượng.

## Minh chứng ảnh ứng viên

`docs/vehicle_examples.csv` ghi một path và SHA-256 mỗi lớp, đều đã xem trực quan và xác minh có trong metadata nguồn. Trạng thái từng hàng là `pending_user_approval`, chưa phải ảnh minh chứng đã được reviewer chấp thuận. Ảnh nguồn và bản sao không đưa vào Git.

Sau khi cài package (`python -m pip install -e .`), xuất bản sao vào thư mục được Git bỏ qua:

```powershell
python -m scripts.export_examples --root Vehicle-10/vehicle-10 --manifest docs/vehicle_examples.csv --out runs/issue5-examples
```

Script kiểm path/split/ID nguồn, SHA-256, mỗi lớp đúng một ảnh và không ghi vào dữ liệu nguồn. Nếu ảnh nguồn thay đổi hoặc bảng sai, lệnh dừng trước khi xuất. Người dùng xem bốn ảnh để duyệt cùng PR; Quân/Thư có thể góp ý thay ứng viên, khi đó cập nhật path/hash trong CSV.
