# Trạng thái kiểm chứng

Cập nhật 2026-12-11. Đây là snapshot; khi tiếp tục phải kiểm tra Git, PR, Issues và file thật.

## Repo và backlog

- Repo GitHub có 11 Issue kỹ thuật mở, tiêu đề `Bước NN/11 [TVx]: tên việc`; mỗi Issue ghi owner, reviewer khác owner, đầu ra và phụ thuộc. Kiểm tra trực tiếp thấy 11 số bước duy nhất, các tham chiếu phụ thuộc tồn tại và không có vòng phụ thuộc. #19 là Issue hạ tầng riêng. Các Issue ngoài phạm vi #2 và #14–#18 đã xóa.
- TV1 (`vhoanglong54`) đã được gán vào Issues #3, #5, #6, #8, #19. TV2/TV3 đã ghi rõ trong tiêu đề và body nhưng chưa có GitHub username để gán assignee.
- PR #20 (dọn repo) và #21 (kiểm định ảnh) vẫn mở, chưa merge; lúc kiểm tra, mỗi PR có CI `python-checks` thành công nhưng chưa có review. Cần review/merge #20 trước, rồi đồng bộ nhánh và review/merge #21. Không bỏ qua bảo vệ `main`.
- Nhánh làm việc cục bộ là `chore/19-source-only-repo-cleanup`. Đợt cập nhật này thêm quy ước owner vào mẫu Issue/CONTRIBUTING và cập nhật checkpoint. Xác minh lại head PR sau khi push.

## Dữ liệu

- Vehicle-10 cục bộ: 36.006 ảnh theo metadata/ZIP/đĩa; 20.756 ảnh thuộc bốn lớp ứng viên. PR #21 giải mã 20.756 ảnh, ghi ba file `.jpg` chứa PNG; kết quả chưa vào `main`.
- Kiểm tra sơ bộ cục bộ cho #4: năm cặp trùng byte trong bốn lớp, gồm hai cặp qua split nguồn. pHash 64-bit với ngưỡng Hamming ≤ 6 cho 83 cặp *ứng viên* gần trùng ngoài cặp byte, 32 cặp khác nhãn. Hai ví dụ khác nhãn đã xem trực quan; kết quả và giới hạn được bàn giao trong comment Issue #4. Script/CSV ở `runs/data-audit/`, Git bỏ qua; chưa qua review và chưa là quyết định lọc/sửa nhãn.
- Chưa có manifest bốn nhãn, test độc lập, loader, mô hình huấn luyện hoặc demo chạy thật. Không gộp `taxi`/`minibus` và không sửa dữ liệu nguồn khi chưa có chính sách được review.
