# Dữ liệu dùng cho mô hình

Sau khi rà soát, lưu manifest cuối cùng với đường dẫn tương đối, nguồn, nhãn gốc, nhãn bốn lớp, split và nhóm ảnh liên quan. Lưu mapping ID nhãn riêng và cố định. Manifest đã được nhóm duyệt có thể đưa lên Git để các thành viên tái tạo cùng một tập dữ liệu; ảnh xử lý sinh ra đặt dưới `images/` và không commit.

Công cụ chuẩn bị, tạo và kiểm định manifest: [hướng dẫn Bước 04](../../docs/MANIFEST.md). Bảng đầu vào còn `pending` sẽ bị từ chối; thư mục `v1/` chỉ tạo sau khi các quyết định dữ liệu đã được review.
