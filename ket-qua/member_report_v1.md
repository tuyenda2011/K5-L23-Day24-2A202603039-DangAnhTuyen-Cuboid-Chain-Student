# Báo cáo thành viên v1 — cập nhật trạng thái L4 tác giả

> Trạng thái: lượt tác giả L4 vòng 1 đã được xác nhận hoàn tất và sẵn sàng bàn giao K1. Vòng 2, QC5, Gold và báo cáo tổng kết vẫn phụ thuộc bằng chứng còn thiếu. Tài liệu này cập nhật theo dữ liệu ngày 10-12-2026; chưa phải báo cáo tổng kết đã được nhóm duyệt.

## Quy ước đo

Chỉ so sánh cùng định nghĩa, mẫu số và nguồn dữ liệu. Số cuboid là số lượng nhãn, không phải thước đo chất lượng. Cảnh báo heuristic không được tính là lỗi nếu chưa có người xác minh bằng bằng chứng camera/LiDAR. Mức đạt mục tiêu vòng 2 chưa tính được vì chưa có kết quả vòng 2 và mục tiêu số được các thành viên xác nhận.

## Nguyễn Thanh Quang — L4; K1 L3; K2 L2

### Vòng 1 — xác nhận và bằng chứng bàn giao

- Pre-label `r0_L4.csv`: 151 cuboid trên sáu frame. Snapshot tác giả khóa `r1_L4_T.csv`: 138 cuboid. Readback CVAT hiện tại: 137 cuboid sau khi xóa s04f00 ID 14; snapshot 138 vẫn được giữ nguyên, không ghi đè.
- API readback xác minh Task 1 / Job 1, đủ sáu frame và khớp byte với snapshot đề nghị `L4_T_continuation_checkpoint_20261210.csv` (137 cuboid; SHA-256 `84a866f56f6e9302855be769d24305a1a1099d7030c17d4189cf29204f5dbb32`). Backup Task 1 mới được lưu riêng và ZIP integrity đạt.
- So sánh trực tiếp snapshot: 14 hộp bị xóa tích lũy, 0 thêm, 0 sửa; tỷ lệ loại bỏ 9,27% (không phải tỷ lệ cải thiện độ chính xác); edit-cost lũy kế 4,2. Có bảng theo frame/class trong `ket-qua/L4_AUTHOR_HANDOFF_REPORT.md`.
- Tác giả Nguyễn Thanh Quang xác nhận đã kiểm tra thủ công annotation trên CVAT đủ sáu frame và xác nhận đủ điều kiện chuyển K1. Trạng thái phần tác giả: **AUTHOR REVIEW COMPLETE — READY FOR K1**.
- Checker ghi 158 cue trên 116 cuboid; rà soát 13 candidate model-only nhưng chưa candidate nào đủ bằng chứng để thêm. Đây không phải số lỗi đã xác nhận. s04f03 ID 95/96 được giữ nguyên vì chưa đủ bằng chứng kết luận duplicate/hình học; K1 lưu ý phân xử riêng.
- Chi tiết, công việc công cụ/người dùng, backup và kết quả theo từng frame/class nằm trong `ket-qua/L4_AUTHOR_HANDOFF_REPORT.md`. Không suy ra precision/recall hoặc Gold từ cue và số hộp.

### Vòng 2 và chỉ số cải thiện

Chưa bắt đầu. Chưa có đầu vào K2 L4 vòng 1, guideline v1/CR được duyệt, hoặc mục tiêu do Quang xác nhận. Vì vậy không tính mức đạt mục tiêu hay thay đổi chất lượng.

### Các phần việc phụ thuộc

| Phần việc | Trạng thái | Bằng chứng còn cần |
| --- | --- | --- |
| K1 L3 vòng 1 | BLOCKED | Snapshot/tác vụ chính thức và xác nhận bàn giao của Lê Trung Tá |
| K2 L2 vòng 1 | BLOCKED | Snapshot L2 K1 của Lê Trung Tá |
| L4 vòng 2 | BLOCKED | L4 K2 vòng 1, guideline v1 và CR được duyệt |
| K1 L2 vòng 2 | BLOCKED | L2 tác giả vòng 2 |
| K2 L3 vòng 2 | BLOCKED | L3 K1 vòng 2 của người được phân công |

## Các thành viên khác

Báo cáo v0 hiện có là baseline nhóm gần nhất. Chưa có snapshot/audit vòng 2, QC5 hoặc Gold chính thức trong workspace để cập nhật số liệu thành viên. Giữ nguyên các mục tiêu chưa được từng thành viên xác nhận; không suy ra điểm từ số lượng cuboid hoặc unit test.

## Kết luận trạng thái

Đây là bản nháp có dữ liệu vòng 1 một phần, không phải báo cáo so sánh vòng 1–vòng 2 hoàn chỉnh. Cần bổ sung các snapshot/audit còn thiếu, mục tiêu đã xác nhận, kết quả QC5 và Gold do Coach công bố trước khi chốt báo cáo.

## Nguồn

`ket-qua/member_report_v0.md`; `ket-qua/snapshots/r0_L4.csv`; `ket-qua/snapshots/r1_L4_T.csv`; CVAT Task 1 / Job 1 API readback; `local/quang-day24/final-review-20261210/` (dữ liệu riêng, không nộp); `local/quang-day24/TASK_STATUS.md`.
