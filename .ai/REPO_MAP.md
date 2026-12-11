# Bản đồ workspace

- detai.txt và YeuCau_DoAn_XuLyAnh.pdf: yêu cầu gốc.
- Vehicle-10/vehicle-10/ và vehicle-10.zip: dữ liệu người dùng chuẩn bị, được Git bỏ qua. Không commit hoặc tải lại.
- docs/DATA.md: kết quả kiểm kê nguồn và giới hạn xác minh; docs/DATA_REVIEW_GUIDE.md: quy trình bàn giao rà trùng/nhãn cho TV2; docs/TASK_ORDER.md: bản đồ 11 bước và GitHub Issue.
- src/vehicle_classifier/, scripts/, app/: mã xử lý và demo; tests/: kiểm thử.
- configs/: cấu hình mẫu; data/: dữ liệu gốc, trung gian và manifest; models/, runs/: artifacts cục bộ được Git bỏ qua.
- .github/: mẫu Issue/PR và CI; CONTRIBUTING.md: quy trình branch, review, merge và handoff.
- .ai/: checkpoint AI; .agents/skills/checkpoint và resume: quy trình cập nhật/khôi phục.
- GitHub Issues #3–#13: 11 bước kỹ thuật, ghi owner `[TVx]` và phụ thuộc; #19 theo dõi việc dọn repo hạ tầng. Issue/PR là nguồn trạng thái task.

- PR Bước 04: worktree D:/xulyanh_issue6, docs/MANIFEST.md và scripts/build_manifest.py; source src/vehicle_classifier/data/manifest.py, tests/test_manifest.py. Các file này trên nhánh feature/6-reviewed-manifest, chưa có ở main/nhánh hạ tầng.

- docs/REQUIREMENTS_CHECK.md: đối chiếu yêu cầu PDF/đề tài với đầu việc và bằng chứng; docs/TV1_CODE_MAP.md: file/branch/worktree của mã TV1.
