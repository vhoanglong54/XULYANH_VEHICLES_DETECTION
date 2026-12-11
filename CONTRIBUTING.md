# Hướng dẫn cộng tác

Repo này dùng **GitHub Flow** cho nhóm ba người. `main` là nhánh lâu dài duy nhất. Mỗi task làm thay đổi repo có một GitHub Issue, một branch ngắn từ `main`, một Pull Request (PR), kiểm thử phù hợp và ít nhất một người khác review trước khi merge. Commit khởi tạo `main` khi repo GitHub còn trống là ngoại lệ kỹ thuật một lần.

## Nguồn yêu cầu và phạm vi

- `YeuCau_DoAn_XuLyAnh.pdf` và `detai.txt` là nguồn yêu cầu gốc; `docs/PROJECT_PLAN.md` đối chiếu từng yêu cầu với sản phẩm cần bàn giao.
- Bài toán chính là **classification** một loại xe nổi bật hoặc một ảnh crop chứa xe, với đúng bốn nhãn: xe máy, ô tô, xe tải, xe buýt. Đếm nhiều xe trong một ảnh cần detection riêng và chỉ là mở rộng.
- Dữ liệu gốc giữ nguyên. Không tự gộp `taxi`/`minibus` hay sửa nhãn khi chưa có kiểm định và quyết định được review.

## Một task từ lúc nhận đến lúc hoàn tất

1. Chọn một Issue có mục tiêu, phạm vi, kết quả bàn giao, tiêu chí hoàn thành, người phụ trách và việc phụ thuộc. Nếu quá lớn để review, tách thành các Issue độc lập; không tạo tầng Epic chỉ để quản lý.
2. Kiểm tra `git status`, bảo đảm không có thay đổi chưa xử lý. Cập nhật `main`, tạo branch theo Issue: `feature/12-dataset-validation`, `fix/16-invalid-image`, `docs/17-project-report` hoặc `chore/18-ci-setup`. Không dùng branch cố định theo tên thành viên.
3. Triển khai trong branch. Chạy kiểm thử liên quan và ghi lệnh, kết quả vào PR. Với thay đổi tài liệu, kiểm tra nội dung và liên kết với yêu cầu gốc; với mã dữ liệu/mô hình, dùng dữ liệu mẫu nhỏ cho test tự động và ghi kiểm tra trên dữ liệu thật nếu có.
4. Commit theo Conventional Commits đơn giản, ví dụ `feat(data): add manifest validator`, `fix(split): keep duplicates together`, `docs: explain dataset source`. Mỗi commit chứa một thay đổi có ý nghĩa; tiêu đề PR cũng dùng dạng này vì repo squash merge. Không cần Commitlint hay Husky.
5. Push branch và mở PR vào `main`, liên kết Issue bằng `Closes #<số>` khi PR hoàn tất task. Dùng draft PR khi cần trao đổi sớm; draft chưa được merge.
6. Người review khác tác giả xác nhận tiêu chí Issue, mã/tài liệu, kết quả test và tác động đến bốn nhãn, dữ liệu hoặc kết quả. Giải quyết mọi comment; sau commit mới làm thay đổi PR, review lại phần đã đổi. Chỉ squash merge khi PR được approve và các check bắt buộc xanh. Xóa branch sau merge.
7. Đồng bộ `main` trước task tiếp theo. Issue chỉ đóng khi kết quả đã vào `main`; GitHub Project là nơi theo dõi trạng thái, không dùng `docs/PROJECT_PLAN.md` làm bảng cập nhật tiến độ hằng ngày.

## Quy tắc kiểm thử và dữ liệu

- CI chỉ kiểm tra những thứ có thể chạy từ repo đã clone: test với fixture nhỏ, cú pháp hoặc lint khi có. CI không tải Vehicle-10, không huấn luyện mô hình và không phụ thuộc GPU.
- PR phải nêu kiểm thử thực tế tương ứng với thay đổi. Không tuyên bố “đã kiểm thử” nếu chỉ đọc mã. Khi CI chưa có check phù hợp, người review xác minh bằng chứng kiểm thử thủ công trước merge.
- Không commit ảnh nguồn, ZIP, model weights, cache, secret hoặc cấu hình máy cá nhân. Kiểm tra danh sách file được stage trước commit; `.gitignore` chỉ là lớp bảo vệ bổ sung.
- Không sửa trực tiếp `Vehicle-10/vehicle-10/`. Ghi quyết định giữ/loại/sửa nhãn và nguồn trong bảng rà soát; manifest phải tái tạo được. Chia train/validation/test sau khi xử lý ảnh trùng; chỉ augmentation trên train; không dùng test để chọn mô hình.
- Với thí nghiệm, ghi seed, phiên bản manifest/split, cấu hình tiền xử lý, mô hình, epoch, batch size, optimizer và learning rate. Kết quả so sánh dùng cùng split và quy tắc đo.

## Handoff giữa thành viên và phiên Codex

- Issue/PR là nguồn trạng thái của **task**: việc đã làm, việc còn dở, lệnh test, kết quả và đường dẫn đầu ra. Người nhận việc tiếp tục từ Issue/PR và kiểm tra branch/commit thực tế.
- `AGENTS.md` là quy tắc cho trợ lý AI; `.ai/PROJECT.md` giữ yêu cầu bền vững, `.ai/DECISIONS.md` giữ quyết định đã chốt, `.ai/REPO_MAP.md` chỉ đường dẫn. `.ai/STATE.md` ghi kết quả đã kiểm chứng; `.ai/HANDOFF.md` là điểm dừng ngắn cho chat tiếp theo. Bộ nhớ AI không thay thế Issue/PR hay tài liệu gốc.
- Khi checkpoint, ghi rõ kết quả thuộc **branch cục bộ**, đã push, hay đã merge vào `main`; đính kèm bằng chứng ngắn và phần chưa kiểm. Không ghi việc chưa merge như trạng thái chung đã hoàn tất. Trước khi tiếp tục, đọc handoff rồi kiểm tra lại branch, file và PR thực tế; tài liệu gốc được ưu tiên nếu bộ nhớ mâu thuẫn.
- Chỉ cập nhật file bộ nhớ sở hữu thông tin vừa thay đổi; không chép toàn bộ tiến độ Issue vào `.ai/`. Khi nhiều branch song song cùng đụng `.ai/STATE.md` hoặc `.ai/HANDOFF.md`, giải quyết conflict theo trạng thái đã xác minh mới nhất trước merge, không chọn nguyên một phía theo thói quen.

## Phân công và quyền merge

Ba lĩnh vực phụ trách chính là Data Pipeline, AI/Model và Application. Một người có thể làm nhiều lĩnh vực; reviewer được chọn theo nội dung PR và phải khác tác giả. Báo cáo là việc chung, chia theo phần mà mỗi người có bằng chứng thực nghiệm. Chỉ cấp quyền và cấu hình bảo vệ `main` sau khi kiểm tra quyền của ba thành viên; quy tắc tối thiểu là một approval, giải quyết comment và check bắt buộc xanh khi CI ổn định.
