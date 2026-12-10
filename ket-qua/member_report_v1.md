# Báo cáo thành viên v1 — BẢN NHÁP / BLOCKED

> Trạng thái: chưa thể chốt kết quả vòng 2. Tài liệu này ghi lại bằng chứng hiện có tại ngày 10-12-2026; không đại diện cho báo cáo tổng kết đã được nhóm duyệt.

## Quy ước đo

Chỉ so sánh cùng định nghĩa, mẫu số và nguồn dữ liệu. Số cuboid là số lượng nhãn, không phải thước đo chất lượng. Cảnh báo heuristic không được tính là lỗi nếu chưa có người xác minh bằng bằng chứng camera/LiDAR. Mức đạt mục tiêu vòng 2 chưa tính được vì chưa có kết quả vòng 2 và mục tiêu số được các thành viên xác nhận.

## Nguyễn Thanh Quang — L4; K1 L3; K2 L2

### Vòng 1 — bằng chứng hiện có

- Prelabel `r0_L4.csv`: 151 cuboid trên sáu frame. Snapshot tác giả đã khóa `r1_L4_T.csv`: 138 cuboid. Lịch sử sửa trước đó ghi 14 false positive đã xóa; live CVAT readback ngày 10-12-2026 còn 137 cuboid sau khi xóa s04f00 ID 14.
- Lượt tiếp tục đã xác minh Task 1 / Job 1 và sáu frame, tạo backup Task 1 trước rà soát, rồi xuất readback riêng 137 cuboid tại `ket-qua/snapshots/L4_T_continuation_checkpoint_20261210.csv` (SHA-256 `84A866F56F6E9302855BE769D24305A1A1099D7030C17D4189CF29204F5DBB32`). Không ghi đè snapshot r1 đã khóa.
- Đã quét overview đa camera/BEV của sáu frame và đối chiếu lại ID với live. Checker mới tạo 158 cue rows trên 116 cuboid. Tập 117 cuboid có cue trong hồ sơ cũ còn 116 đối tượng hiện hành vì ID 14 đã bị xóa. Các cue được dùng để định hướng xem xét, không được tính thành lỗi xác nhận.
- Coverage continuation có một dòng cho mỗi cuboid hiện hành, kèm nhãn CVAT, crop/overview camera, LiDAR top/side/front và chẩn đoán point support/ground/PCA. Đây là screening có ghi bằng chứng, chưa phải adjudication hoàn chỉnh; không có đối tượng nào được đánh dấu PASS. Không có chỉnh sửa mới đạt ngưỡng bằng chứng trong lượt này; annotation live không đổi.
- s04f03 ID 95/96 vẫn mơ hồ: camera thấy vùng một xe tối sau lan can, LiDAR có 17/10 điểm và các return chồng lấn. Giữ nguyên hai hộp vì chưa đủ căn cứ xác định duplicate hoặc geometry đúng. Sáu frame được quét ở mức overview, nhưng 13 candidate model-only lịch sử đã được camera-screen và đo mật độ điểm lân cận LiDAR; chưa candidate nào được xác nhận để thêm. pred-18 s04f00 là xe đạp không có người nhìn thấy; pred-26 s04f05 có thể trùng Pedestrian ID141. Quét missing/false-positive toàn cảnh 50 m, occlusion và adjudication đầy đủ class/center/yaw/dimensions/bottom vẫn còn mở.
- Chi phí hiệu chỉnh lũy kế trong hồ sơ trước là 4,2; không đổi trong lượt tiếp tục này. Không có số đo vòng 2 hoặc chỉ số chất lượng mới để báo cáo. L4 chưa sẵn sàng khóa hoặc bàn giao.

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
