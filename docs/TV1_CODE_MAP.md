# Vị trí mã TV1

Các branch/worktree dưới đây cùng một Git repo. `D:/xulyanh_final` đang mở nhánh hạ tầng; file thuộc nhánh khác có thể chưa thấy trong IDE tại thư mục này. `main` chưa có các PR cho tới khi người dùng duyệt và merge. Không copy mã giữa worktree để tích hợp; đồng bộ branch qua Git.

| Công việc | File chính tính từ gốc branch | Branch / worktree hiện tại |
| --- | --- | --- |
| Kiểm cấu trúc nguồn | `scripts/check_source.py` | Nhánh hạ tầng `chore/19-source-only-repo-cleanup`, thư mục `D:/xulyanh_final`; cũng có trên các nhánh con. |
| Kiểm định ảnh | `scripts/audit_vehicle10.py`, `tests/test_audit_vehicle10.py`, `docs/DATA.md` | [feature/3-dataset-decode-audit](https://github.com/vhoanglong54/XULYANH_VEHICLES_DETECTION/tree/feature/3-dataset-decode-audit), worktree `D:/xulyanh_issue3`, PR **Kiểm kê nguồn và kiểm định ảnh Vehicle-10**. |
| Mapping nhãn, xuất minh chứng | `src/vehicle_classifier/labels.py`, `scripts/export_examples.py`, `tests/test_labels_and_examples.py`, `docs/vehicle_examples.csv`, `docs/LABEL_POLICY_DRAFT.md` | [feature/5-label-policy-and-examples](https://github.com/vhoanglong54/XULYANH_VEHICLES_DETECTION/tree/feature/5-label-policy-and-examples), worktree `D:/xulyanh_issue5`, PR **Chốt bốn nhãn, quy tắc chọn ảnh và ảnh minh chứng**. |
| Manifest và chia tập | `src/vehicle_classifier/data/manifest.py`, `scripts/build_manifest.py`, `tests/test_manifest.py`, `docs/MANIFEST.md` | [feature/6-reviewed-manifest](https://github.com/vhoanglong54/XULYANH_VEHICLES_DETECTION/tree/feature/6-reviewed-manifest), worktree `D:/xulyanh_issue6`, PR **Tạo manifest sạch và chia train/validation/test**. Nhánh này chứa cả mã kiểm định và nhãn ở trên. |

Logic nhãn/manifest dùng chung nằm trong `src/`; `scripts/` cung cấp lệnh chạy. Các thư mục `src/vehicle_classifier/models/` và `app/` hiện là khung; chưa có mã train/infer/model thật của TV1. `models/` dành cho weights cục bộ được Git bỏ qua, không phải nơi viết logic model.

Mở `D:/xulyanh_issue6` trong IDE để xem toàn bộ phần mã TV1 đã chuẩn bị; dùng `python -m pip install -e . pytest` trong môi trường của branch đó trước khi chạy lệnh. Dataset hiện có ở workspace chính, có thể truyền `--root D:/xulyanh_final/Vehicle-10/vehicle-10` khi chạy từ worktree khác. Chưa cần chép hoặc tải lại ảnh.
