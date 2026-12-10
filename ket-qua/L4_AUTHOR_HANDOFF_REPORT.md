# Báo cáo bàn giao chính thức — tác giả L4 vòng 1

| Trường | Trạng thái |
| --- | --- |
| Ngày bàn giao thực tế | 10-12-2026 |
| Trạng thái tác giả | AUTHOR REVIEW COMPLETE — READY FOR K1 |
| Người nhận kiểm K1 | Nguyễn Cao Ngọc Đức |
| Người kiểm K2 tiếp theo | Trần Thọ Lâm |
| Trạng thái CVAT readback | Task `annotation`; Job 1 `new`, chưa gán người kiểm |

## A. Thông tin cá nhân và phạm vi

| Trường | Thông tin |
| --- | --- |
| Họ tên | Nguyễn Thanh Quang |
| Mã học viên | 2A202603083 |
| Vai trò | Tác giả L4 vòng 1 |
| Nhánh GitHub | `thanhQuang` |
| CVAT | Task 1 (`Day24-L4-2A202603083`) / Job 1 |
| Phạm vi | Sáu frame `s04f00`–`s04f05` |

## B. Công việc và nguồn xác nhận

- **Công cụ và dữ liệu:** pre-label PointPillars được lưu tại `r0_L4.csv`; hồ sơ sửa trước đó ghi các false positive đã loại. Báo cáo này tính lại số lượng trực tiếp từ snapshot pre-label, snapshot tác giả khóa và CSV continuation; xuất readback trực tiếp từ CVAT API để đối chiếu Task/Job, tên frame, nhãn, ID và hình học; tính SHA-256; tải backup Task 1 và kiểm tra ZIP.
- **Rà soát có bằng chứng:** cuboid được xem qua camera nhiều góc, LiDAR và BEV để xem class, tâm, kích thước, yaw, đáy/ground, occlusion, false positive, duplicate và missing object. Screening tool ghi được 158 cue heuristic trên 116 cuboid và rà 13 candidate model-only. Cue/candidate là đầu mối rà soát, không phải lỗi xác nhận.
- **Xác nhận của tác giả:** theo xác nhận trực tiếp của Nguyễn Thanh Quang trong yêu cầu này, tác giả đã kiểm tra thủ công annotation L4 trên CVAT, đủ sáu frame, và xác nhận chất lượng hiện tại đạt điều kiện chuyển K1.
- **Cách đọc trạng thái:** trạng thái chuyển giao ghi nhận xác nhận thủ công của tác giả. Coverage/heuristic CSV là hồ sơ hỗ trợ; các cue chưa được phân xử riêng vẫn là cảnh báo cần người kiểm tiếp tục xem xét.

## C. Kết quả định lượng

So sánh theo `(frame, ID)` giữa pre-label và snapshot đề nghị: 151 hộp đầu vào, 137 hộp cuối; không thêm hoặc sửa hình học, loại 14 hộp. Tỷ lệ hộp bị loại bỏ là **9,27%** (= 14/151). Đây là tỷ lệ loại bỏ trong lần hiệu chỉnh, **không phải** tỷ lệ cải thiện độ chính xác. Edit-cost lũy kế được ghi nhận là **4,2**.

| Mốc snapshot | Cuboid | Khác biệt |
| --- | ---: | --- |
| Pre-label `r0_L4.csv` | 151 | Mốc ban đầu |
| Snapshot tác giả khóa `r1_L4_T.csv` | 138 | Ít hơn r0 13 hộp |
| CVAT hiện tại / snapshot đề nghị continuation | 137 | Ít hơn r1 thêm 1 hộp (s04f00 ID 14) |

Số hộp thêm: **0**; số hộp sửa: **0**; số hộp xóa tích lũy: **14**. Đối chiếu row-level cho thấy 13 hộp đã bị loại trước snapshot r1 khóa và một hộp (s04f00 ID 14) bị xóa sau đó. Tổng chi phí hiệu chỉnh 4,2 là số lũy kế trong hồ sơ.

### Theo frame

| Frame | Pre-label | Cuối | Thêm | Sửa | Xóa |
| --- | ---: | ---: | ---: | ---: | ---: |
| s04f00 | 23 | 21 | 0 | 0 | 2 |
| s04f01 | 25 | 23 | 0 | 0 | 2 |
| s04f02 | 24 | 24 | 0 | 0 | 0 |
| s04f03 | 24 | 24 | 0 | 0 | 0 |
| s04f04 | 24 | 20 | 0 | 0 | 4 |
| s04f05 | 31 | 25 | 0 | 0 | 6 |
| **Tổng** | **151** | **137** | **0** | **0** | **14** |

### Theo class

| Class | Pre-label | Cuối | Thêm | Sửa | Xóa |
| --- | ---: | ---: | ---: | ---: | ---: |
| Car | 130 | 127 | 0 | 0 | 3 |
| Cyclist | 14 | 4 | 0 | 0 | 10 |
| Pedestrian | 7 | 6 | 0 | 0 | 1 |
| **Tổng** | **151** | **137** | **0** | **0** | **14** |

Checker ghi 158 cue trên 116 cuboid; rà soát 13 candidate model-only. Không có candidate nào được thêm do chưa đủ bằng chứng xác nhận. Cue heuristic không được tính thành lỗi.

## D. Ca cần K1 chú ý

- **s04f00 ID 14:** hộp Car ở vùng hàng rào/tường ven đường đã bị xóa sau khi tác giả xác nhận false positive. Vì vậy r1 khóa còn 138, còn CVAT hiện tại và snapshot đề nghị còn 137.
- **s04f03 ID 95/96:** giữ cả hai hộp. Hình ảnh và các điểm LiDAR chồng lấn chưa đủ kết luận là một hay hai xe hoặc chọn hình học đúng; K1 cần phân xử bằng các góc camera và LiDAR ghép.
- **13 candidate model-only:** đã rà soát; chưa candidate nào có đủ bằng chứng để thêm. K1 có thể kiểm lại danh sách candidate và quyết định giữ/loại riêng.
- **Cảnh báo heuristic:** 158 cue trên 116 cuboid là dấu hiệu cần xem xét. Chúng không tự xác nhận lỗi class, tâm, yaw, đáy, kích thước, occlusion, duplicate hay bỏ sót vật. Không có xử lý riêng nào được suy ra chỉ từ cue.

## E. Xác nhận của tác giả

> Nguyễn Thanh Quang đã trực tiếp kiểm tra annotation L4 trên CVAT và xác nhận bản hiện tại đủ điều kiện bàn giao cho người kiểm K1. Đây là xác nhận hoàn thành lượt tác giả, không phải kết quả nghiệm thu QC5 hoặc xác nhận Gold.

## F. Snapshot, tính toàn vẹn và kết luận

Snapshot đề nghị bàn giao là `ket-qua/snapshots/L4_T_continuation_checkpoint_20261210.csv`, xuất từ CVAT API. Task/Job được xác minh là 1/1; đủ sáu frame; API readback khớp byte với snapshot, có 137 cuboid. Task ở trạng thái `annotation`, Job ở trạng thái `new`, chưa gán người kiểm. SHA-256: `84a866f56f6e9302855be769d24305a1a1099d7030c17d4189cf29204f5dbb32`.

Backup CVAT Task 1 đã lưu riêng trong `local/quang-day24/backups/L4-author-handoff-20261210/`; file ZIP qua kiểm tra toàn vẹn. SHA-256 backup: `6edd1a31c0133d59f7157196d1e56ddee67e8418b124ea80177df160566049ea`. Backup không thuộc hồ sơ công khai.

Kiểm tra hồ sơ: `python -m pytest --import-mode=importlib -q tests` — 20 passed; `python -m unittest discover -s tests -v` — 20/20 passed; `git diff --check` — đạt. `python -m labkit --checkpoint round-1` chưa PASS do thiếu `session.md`, `ket-qua/audit_log_r1.csv` và `ket-qua/schedule.csv` của hồ sơ nhóm. Thiếu các tệp này không ngăn bàn giao phần tác giả L4 đã hoàn tất.

**Kết luận:** AUTHOR REVIEW COMPLETE — READY FOR K1. K1: Nguyễn Cao Ngọc Đức; K2 tiếp theo: Trần Thọ Lâm. Đề nghị K1 lưu ý ID 95/96, 13 candidate chưa đủ bằng chứng để thêm và không coi cue heuristic là lỗi đã xác nhận. Ngày bàn giao: **10-12-2026**.

Xác nhận tác giả này không thay thế K1/K2 review, QC5, Gold report hay báo cáo tổng kết. Các việc đó vẫn phụ thuộc người được phân công và hồ sơ tương ứng.
