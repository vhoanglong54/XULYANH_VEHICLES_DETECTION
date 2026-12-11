# Quy trình cộng tác

Repo dùng GitHub Flow. Mỗi thay đổi có Issue, branch riêng, PR vào main, kiểm thử và người dùng (`vhoanglong54`) duyệt PR. Chỉ squash merge khi CI xanh và người dùng đồng ý; góp ý kỹ thuật của thành viên khác là tùy chọn.

## Một task

1. Nhận Issue có tiêu đề `Bước NN [TVx]: tên việc` (hoặc `Hạ tầng [TVx]: tên việc`). Các bước hiện tại đánh số liên tục từ `01` đến `11`; đây là thứ tự phụ thuộc, không buộc task độc lập phải làm lần lượt. Số `#` là ID GitHub để mở liên kết, không phải số bước. Xem [thứ tự, phụ thuộc và tài khoản thành viên](docs/TASK_ORDER.md). `TVx` là owner; gán GitHub assignee tương ứng. Kiểm tra tiêu chí hoàn thành và quan hệ Blocked by. Có thể chuẩn bị mã/fixture trên branch phụ thuộc khi chưa có dữ liệu cuối.
2. Kiểm tra git status, cập nhật main, rồi tạo branch dạng feature/<issue>-<slug>, fix/<issue>-<slug>, docs/<issue>-<slug> hoặc chore/<issue>-<slug>.
3. Chỉ sửa phạm vi của Issue. Chạy test liên quan và ghi lệnh, kết quả thực tế vào PR.
4. Commit theo Conventional Commits, ví dụ feat(data): add manifest validator. Tiêu đề PR trùng tiêu đề Issue, gồm số bước và `[TVx]`; số PR do GitHub cấp riêng.
5. PR liên kết Issue bằng Closes #<issue>. Người dùng xem thay đổi và kết quả test để duyệt; không cần chờ thêm Quân/Thư duyệt.
6. Sau khi người dùng duyệt PR và CI xanh, squash merge rồi đồng bộ main. Issue chỉ đóng khi kết quả đã vào main.

Người dùng có thể duyệt bằng bình luận trên PR hoặc trong chat nêu rõ PR cần merge; không bắt buộc nút Approve vì tài khoản người dùng cũng có thể là tác giả PR. GitHub được đặt 0 approval bắt buộc, vẫn yêu cầu PR và CI. Phần triển khai xong gắn `status:implemented`; phần thiếu đầu vào gắn `status:blocked`. Không coi code có sẵn là đã có dữ liệu sạch hoặc kết quả train.

## Dữ liệu và thí nghiệm

- Bốn nhãn cố định: xe máy, ô tô, xe tải, xe buýt. Không tự gộp taxi hoặc minibus.
- Giữ dữ liệu nguồn nguyên vẹn. Không commit ảnh nguồn, ZIP, weights, cache, secret hoặc cấu hình máy cá nhân.
- Manifest phải tái tạo được; ảnh/nhóm trùng không được nằm ở nhiều split. Chỉ augmentation trên train; không dùng test để chọn mô hình.
- Ghi seed, phiên bản manifest, cấu hình và chỉ số cho từng lần chạy. So sánh mô hình và tiền xử lý trên cùng split.
- CI dùng fixture nhỏ, không tải dataset và không cần GPU. Kiểm tra trên dữ liệu thật được ghi riêng trong PR.

## Handoff

Issue và PR là nguồn trạng thái task: commit/branch, đầu ra, lệnh test, kết quả và việc còn dở. Phân biệt thay đổi cục bộ, đã push và đã merge.

AGENTS.md quy định cho trợ lý AI; .ai/ là checkpoint, có thể lỗi thời. Khi tiếp tục, kiểm tra Git, PR và file thật trước khi dựa vào checkpoint. Nếu nhiều branch sửa cùng file .ai/, giải quyết conflict theo trạng thái đã xác minh mới nhất. Mọi cập nhật Git/GitHub do trợ lý thực hiện cần người dùng duyệt phạm vi trước.
