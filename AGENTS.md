# Quy tắc làm việc trong workspace

- Giao tiếp với người dùng bằng tiếng Việt.
- Khi báo tiến độ hoặc bàn giao, gọi Issue bằng tên đầy đủ (ví dụ `Bước 01 [TV1]: Kiểm kê nguồn và kiểm định ảnh Vehicle-10`), có thể kèm số Issue để tra cứu; không chỉ dùng `#3`, `#4` nếu người dùng phải tự đoán tên việc. `Bước 01` đến `Bước 11` là thứ tự công việc; số `#` là ID GitHub, không dùng làm thứ tự.
- Khi giao việc, tạo/cập nhật Issue cụ thể và gán đúng Assignee; ghi mục tiêu/yêu cầu gốc, đầu vào và nhánh bắt đầu, các bước làm, file/đầu ra, lệnh kiểm tra, tiêu chí xong, phụ thuộc và bàn giao tiếp cho ai. Nhắc đúng tài khoản trong bình luận bàn giao; phân biệt phần làm ngay với phần chờ đầu vào. Dùng mẫu `.github/ISSUE_TEMPLATE/task.yml`, không chỉ báo phân công trong chat.
- Chỉ gắn GitHub Blocked by khi công việc thực sự chưa thể thực hiện với đầu vào hiện có. Nếu đã có nhánh bàn giao hoặc phần hợp đồng/mock có thể làm ngay, ghi phần chờ chốt riêng trong Issue; không để quan hệ phụ thuộc khiến mọi thành viên cùng hiện Blocked.
- Repo chỉ quản lý mã nguồn, cấu hình, kiểm thử, tài liệu kỹ thuật và checkpoint AI; công việc viết báo cáo khoa học nằm ngoài repo. Giữ PDF và detai.txt làm nguồn yêu cầu cho phần mã.
- Khi tiếp tục từ phiên trước, đọc `.ai/STATE.md` và `.ai/HANDOFF.md` trước; kiểm tra trạng thái thực tế của các đường dẫn liên quan rồi mới hành động.
- Chỉ đọc tài liệu liên quan đến nhiệm vụ: `.ai/PROJECT.md` cho yêu cầu bền vững, `.ai/DECISIONS.md` cho quyết định, `.ai/REPO_MAP.md` để tìm file. Tài liệu gốc `YeuCau_DoAn_XuLyAnh.pdf` và `detai.txt` có ưu tiên cao hơn bộ nhớ nếu có mâu thuẫn.
- Sau thay đổi hoặc quyết định quan trọng, cập nhật đúng file sở hữu thông tin đó. Kết thúc một giai đoạn hoặc khi người dùng muốn chuyển chat, dùng skill `checkpoint` để cập nhật trạng thái và bàn giao. Không sao chép cùng nội dung giữa các file.
- Phân biệt điều đã kiểm chứng trực tiếp, điều người dùng/tác giả công bố và điều chưa xác minh; ghi nguồn bằng đường dẫn hoặc URL ngắn khi cần.
- Không quét toàn bộ ảnh, ZIP, model weights, cache hay file sinh ra nếu nhiệm vụ không cần; ưu tiên kiểm tra cấu trúc và metadata trước.
- Không lưu API key, token, mật khẩu hoặc bí mật vào bộ nhớ. Không tự tải lại dataset: người dùng đã chọn tự tải; chỉ thay đổi khi có yêu cầu mới.
- Đề tài có đúng bốn nhãn: xe máy, ô tô, xe tải, xe buýt. Không tự đổi ontology hay gộp `taxi`/`minibus` vào nhãn khác nếu chưa kiểm tra và thống nhất.
- Repo dùng GitHub Flow: mỗi task triển khai trên branch riêng, mở Pull Request, có kiểm thử phù hợp và người dùng duyệt PR trước khi merge vào `main`; góp ý của TV2/TV3 là tùy chọn, không yêu cầu thêm approval. Xem `CONTRIBUTING.md`; Issue/PR là nguồn trạng thái task, bộ nhớ `.ai/` chỉ là checkpoint có thể lỗi thời.
- Với mọi thao tác cập nhật Git/GitHub do trợ lý AI thực hiện (commit, push, PR, Issue, Project, merge, cấu hình), phải có người dùng duyệt phạm vi thao tác trước. Lệnh đọc để kiểm tra trạng thái không phải cập nhật. Ủy quyền tiếp tục có hiệu lực trong cùng nhiệm vụ cho phạm vi đã nêu, không hỏi lại cho từng commit/push/cập nhật Issue; xin duyệt khi mở rộng phạm vi hoặc trước merge nếu người dùng chưa duyệt PR đó.
