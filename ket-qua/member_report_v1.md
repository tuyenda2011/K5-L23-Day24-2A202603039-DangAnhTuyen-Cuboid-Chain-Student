# Báo cáo thành viên v1 — BẢN NHÁP / BLOCKED

> Trạng thái: chưa thể chốt kết quả vòng 2. Tài liệu này ghi lại bằng chứng hiện có tại ngày 10-12-2026; không đại diện cho báo cáo tổng kết đã được nhóm duyệt.

## Quy ước đo

Chỉ so sánh cùng định nghĩa, mẫu số và nguồn dữ liệu. Số cuboid là số lượng nhãn, không phải thước đo chất lượng. Cảnh báo heuristic không được tính là lỗi nếu chưa có người xác minh bằng bằng chứng camera/LiDAR. Mức đạt mục tiêu vòng 2 chưa tính được vì chưa có kết quả vòng 2 và mục tiêu số được các thành viên xác nhận.

## Nguyễn Thanh Quang — L4; K1 L3; K2 L2

### Vòng 1 — bằng chứng hiện có

- Pre-label `r0_L4.csv`: 151 cuboid trên sáu frame `s04f00`–`s04f05`.
- Snapshot tác giả đã theo dõi `r1_L4_T.csv`: 138 cuboid. Lượt trước đã xóa 13 false positive có bằng chứng.
- Đọc lại CVAT sau lượt xử lý tiếp theo: 137 cuboid. Đã xác nhận và xóa thêm s04f00 ID 14 (E6); tổng lịch sử xóa đã xác minh là 14. Không có cuboid thêm hoặc chỉnh hình học trong lượt xử lý gần nhất. Chi phí hiệu chỉnh lũy kế được ghi là 4,2 theo quy ước của hồ sơ trước.
- s04f03 ID 95 và 96 đã được xem qua cam01/cam03/cam06 và LiDAR. Chưa đủ căn cứ xác định là một hay hai vật thể; giữ nguyên để phân xử.
- Trong 138 đối tượng của ma trận coverage, 3 trường hợp ưu tiên đã được xem trực tiếp ở lượt gần nhất; 1 lỗi được xác nhận. Đây không phải kiểm tra toàn bộ. Ma trận cũ còn 28 `AMBIGUOUS` và 110 `NOT_REVIEWED`; sáu frame có lượt quét camera/LiDAR nhưng kết quả vẫn `PARTIAL_NOT_ADJUDICATED`. Occlusion chưa được xác minh toàn diện.
- Rà soát offline L3 K1 đã xem 43 cuboid và chưa xác nhận lỗi; không xuất snapshot/audit K1 chính thức vì không có task/job và bàn giao đầu vào chính thức.

### Vòng 2 và chỉ số cải thiện

BLOCKED. Chưa có chuỗi snapshot vòng 1 đầy đủ cho L4, guideline v1 được duyệt, Change Request được duyệt, mục tiêu cải thiện đã xác nhận, hoặc đầu vào K2 L4 để bắt đầu vòng 2. Vì vậy không có giá trị vòng 2, không tính công thức mức đạt mục tiêu và không kết luận chất lượng tăng/giảm.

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
