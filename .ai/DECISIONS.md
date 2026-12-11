# Quyết định và phương án

## Đã thống nhất / người dùng xác nhận

- Tuân thủ tuyệt đối PDF và bốn nhãn của `detai.txt`; nguồn gợi ý ban đầu cần được xem xét đúng bản chất. Việc bổ sung nguồn ngoài dựa trên lời xác nhận của giảng viên do người dùng cung cấp.
- Người dùng tự tải dataset. Không tải lại hoặc thay thế dữ liệu thay người dùng nếu chưa có chỉ dẫn mới.
- Nhiệm vụ chính là **classification**; đếm nhiều xe là mở rộng tùy chọn, cần detection và không được ngầm coi là đã giải quyết bởi classifier.
- Tạm thời tập trung vào cấu trúc project/dữ liệu, chưa triển khai báo cáo. Chưa chốt kiến trúc mô hình, framework ứng dụng hoặc quy tắc cuối cùng cho `taxi`/`minibus`.
- Theo người dùng trong chat ngày 2026-12-11: dùng chính `D:/xulyanh_final` làm một repo cộng tác, GitHub Flow với một nhánh lâu dài `main`; mỗi task triển khai có nhánh riêng, Pull Request, người khác review và kiểm thử phù hợp trước khi merge. GitHub Issues là nơi giao việc; GitHub Projects, CI cơ bản, Conventional Commits và bộ nhớ AI nên có. Chưa cần `develop`, Git Flow đầy đủ, Epic phức tạp, nhiều môi trường, MCP bộ nhớ hoặc tự động hóa toàn bộ Git workflow.
- Mọi thao tác **cập nhật Git/GitHub** về sau phải trình người dùng duyệt trước khi thực hiện. Người dùng đã cho phép riêng trong chat ngày 2026-12-11 để hoàn thiện khung repo, phân chia task, cấu hình cộng tác và cập nhật lên GitHub trong lượt hiện hành; không suy ra ủy quyền tự động cho các lượt sau. Chỉ ghi “đã cấu hình/đã push” sau khi kiểm tra thực tế.

## Kết luận phân tích dữ liệu

- Kaggle `sshikamaru/car-object-detection` là dữ liệu **phát hiện ô tô**, có bounding box cho một phần ảnh; không cung cấp nhãn bốn loại xe. Không dùng ảnh không có box làm “không có xe”, không gán cả ảnh đa đối tượng thành `car` chỉ vì có một box.
- Vehicle-10 (https://github.com/yjzhai-cs/Vehicle-10) là ứng viên bổ sung phù hợp về tên bốn lớp `car`, `motorcycle`, `bus`, `truck`. Dùng bốn lớp đó trước; `taxi → car` và `minibus → bus` chỉ là khả năng sau khi kiểm tra ảnh/định nghĩa nhãn, chưa được chốt.
- README Vehicle-10 ghi nhận dữ liệu tổng hợp/lọc từ ba nguồn: Kaggle `mrtontrnok/5-vehichles-for-multicategory-classification`, Kaggle `marquis03/vehicle-classification` và TAU Vehicle Type Recognition Competition. Đây là thông tin tác giả công bố, chưa kiểm chứng nguồn gốc từng ảnh.
- Bộ Kaggle bốn lớp khoảng 400 ảnh (`kaggleashwin/vehicle-type-recognition`) đã bị loại khỏi hướng chính vì quá nhỏ so với quy mô nguồn gốc và kỳ vọng dự án; không đề xuất lại như giải pháp đủ dữ liệu.
- MIO-TCD từng được khảo sát như nguồn rất lớn, nhưng chưa chọn vì đường dẫn chính là website riêng ngoài nhóm nguồn nêu trong PDF, cần quy tắc gộp nhiều loại truck và ảnh camera giao thông có thể lệch với ảnh demo. Không đưa vào kế hoạch hiện tại nếu chưa giải quyết các điểm này.
- Repo Vehicle-10 chứa mã nguồn và ảnh ghép ví dụ; dữ liệu thật được tác giả cung cấp bằng ZIP riêng. Script của repo hướng tới 10 lớp, không dùng nguyên trạng cho bài toán 4 lớp.
- Hướng xử lý **đề xuất, chưa thực hiện**: giữ dữ liệu gốc; kiểm tra ảnh lỗi/nhãn/trùng; lập manifest nguồn–nhãn–split; chia train/val/test chống rò rỉ ảnh trùng; resize giữ tỉ lệ, normalize, augmentation chỉ trên train; đo thêm ảnh chụp ngoài nguồn để xem độ tổng quát hóa. Tỉ lệ split và quy tắc gộp lớp chưa quyết định.
