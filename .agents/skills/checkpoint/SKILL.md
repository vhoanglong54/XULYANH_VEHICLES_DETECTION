---
name: checkpoint
description: Lưu checkpoint và bàn giao ngữ cảnh cho đồ án tại workspace này khi kết thúc một giai đoạn, có quyết định quan trọng hoặc người dùng muốn chuyển chat Codex.
---

# Checkpoint dự án

1. Đọc `AGENTS.md`, `.ai/STATE.md`, `.ai/HANDOFF.md`; chỉ mở thêm file liên quan đến thay đổi vừa hoàn thành.
2. Kiểm tra kết quả thực tế của công việc vừa làm trước khi ghi. Ghi bằng chứng ngắn gọn: file/đường dẫn, phép kiểm hoặc kết quả chạy; phân biệt điều đã xác minh, điều được báo lại và điều chưa kiểm.
2a. Nếu task dùng Git, kiểm tra branch và trạng thái thực tế. Ghi rõ thay đổi chỉ nằm cục bộ, đã push, đang chờ PR hay đã merge. Issue/PR giữ chi tiết task; không mô tả việc chưa merge như kết quả chung của `main`.
3. Cập nhật `.ai/STATE.md` bằng tiến độ, việc còn dở, rủi ro và bằng chứng mới. Chỉ sửa `.ai/DECISIONS.md` khi có quyết định mới, `.ai/PROJECT.md` khi mục tiêu/yêu cầu bền vững đổi, `.ai/REPO_MAP.md` khi đường dẫn quan trọng đổi.
4. Viết lại `.ai/HANDOFF.md` ngắn gọn: điểm dừng, bước tiếp theo có thể làm, các phụ thuộc và điều phải kiểm tra lại. Không nhân bản toàn bộ `STATE.md`.
4a. Khi nhiều branch cùng sửa bộ nhớ, giải quyết conflict bằng trạng thái được kiểm chứng gần nhất. Không dùng snapshot handoff làm bằng chứng thay cho branch, PR hoặc file thực tế.
5. Không lưu secrets; không đọc/quét toàn bộ dataset, ZIP, weights hay cache chỉ để checkpoint. Không tự commit, tải dữ liệu hoặc chạy training vì skill này.
6. Báo người dùng checkpoint đã ghi vào file nào và giới hạn xác minh còn lại.
