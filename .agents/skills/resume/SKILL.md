---
name: resume
description: Khôi phục ngữ cảnh đồ án từ bộ nhớ workspace khi bắt đầu chat Codex mới hoặc tiếp tục công việc sau một phiên trước.
---

# Tiếp tục dự án

1. Đọc `AGENTS.md`, `.ai/STATE.md` và `.ai/HANDOFF.md` trước.
2. Dựa trên nhiệm vụ hiện tại, chỉ đọc thêm phần liên quan trong `.ai/PROJECT.md`, `.ai/DECISIONS.md`, `.ai/REPO_MAP.md` và tài liệu/source gốc cần đối chiếu. Ưu tiên PDF và `detai.txt` khi bộ nhớ mâu thuẫn nguồn gốc.
3. Kiểm tra trực tiếp những file/trạng thái quyết định bước tiếp theo; xem checkpoint là snapshot, không phải chứng cứ rằng file ảnh, model hoặc kết quả vẫn còn nguyên.
3a. Nếu task dùng Git, xác minh branch, thay đổi chưa commit, commit đã push và trạng thái PR/merge trước khi dựa vào handoff. Đọc Issue/PR để biết trạng thái task; phân biệt kết quả trên branch với kết quả đã vào `main`.
4. Nêu ngắn gọn điểm đã xác minh, chỗ lệch so với handoff và việc tiếp tục phù hợp; rồi thực hiện yêu cầu mới trong phạm vi được phép. Không suy đoán những ngữ cảnh đã mất.
5. Chỉ cập nhật bộ nhớ khi trạng thái hoặc quyết định thực sự thay đổi; dùng skill `checkpoint` khi kết thúc giai đoạn hoặc trước khi chuyển chat.
