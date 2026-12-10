# Bàn giao Day 24 của Nguyễn Cao Ngọc Đức

## K1 vòng 1 của L4

Đã rà ngoại tuyến bản L4 Quang bàn giao từ nhánh `thanhQuang`, commit `4a6d0c3`, tệp `ket-qua/snapshots/L4_T_continuation_checkpoint_20261210.csv`. Bản này có 137 hộp trên `s04f00`–`s04f05`. So với `r1_L4_T.csv` trên `main`, bản bàn giao bỏ hộp `s04f00 #14`. Các hộp trong audit có cùng ID và giá trị trên cả hai bản.

| Việc cần áp dụng trên CVAT máy Quang | Frame và ID |
| --- | --- |
| Xóa 6 hộp `Car` bám vào xe gắn LiDAR | `s04f00 #23`, `s04f01 #47`, `s04f02 #70`, `s04f03 #89`, `s04f04 #117`, `s04f05 #135` |
| Xóa hộp `Car` bám vào biển chỉ hướng | `s04f02 #67` |
| Bật `occluded` cho xe bị người đi bộ che | `s04f01 #38` |

Bằng chứng từng hộp và trạng thái sửa nằm trong [audit của Đức](audit_log_r1_duc.csv). Khi có quyền vào Task 1 / Job 1 trên máy Quang, áp dụng các sửa đã xác nhận, rà tiếp các ca mở, lưu và xuất `r1_L4_K1.csv` để Lâm kiểm K2. Hiện các dòng audit đều ghi `da_sua=khong`.

Script nhóm gắn 29 cờ hướng và 39 cờ đáy. Hai hộp `s04f03 #95/#96` còn chờ phân xử. Hình chiếu camera chồng lấn, nhưng tâm hai hộp cách nhau 2,22 m và BEV-IoU khoảng 0,101. Cần xem thêm LiDAR và đối chiếu phần xe bị hàng rào che trước khi quyết định.

## L1 và các lượt còn chờ

- L1 đã có `r0_L1.csv` (173 hộp), `r1_L1_T.csv` (123 hộp) và `r1_L1_K1.csv` (121 hộp). Trong 121 ID chung giữa T và K1, 22 hộp có chênh đáy tuyệt đối trên 0,30 m. Đây là số chênh giữa hai lượt. Dùng Side/Front và cao độ đường tại từng vật để đối chiếu trước khi ghi lỗi E2.
- Đề xuất cho Quang khi tổng hợp mục tiêu vòng 2. Kiểm đáy tại vị trí từng vật trước khi lưu, rồi đo lại tỷ lệ hộp chung có chênh đáy T–K1 trên 0,30 m theo cùng cách tính. Số vòng 1 là 22/121 (18,2%). Mục tiêu đề xuất là ≤10%.
- K2 vòng 1 của Đức ở L3 chờ `r1_L3_K1.csv` từ Quang và quyền vào job trên máy Tá. Vòng 2 chờ các lượt vòng 1 liên quan và guideline v1 được chốt.
- Đề xuất đổi quy tắc để nhóm duyệt. Bổ sung vào `R-DIEM-01` bước xem vùng sát gốc LiDAR và ảnh camera hai bên để nhận ra hộp bám vào xe thu dữ liệu. Bằng chứng là 6 hộp E6 trên 6 frame L4 trong audit này. Trạng thái `cho_duyet`.
