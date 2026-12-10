# Báo cáo thành viên v0 — số liệu vòng 1 hiện có

**Trạng thái:** Bản v0 trước vòng 2, tổng hợp theo bằng chứng đang có (2026-12-10). Số đo cá nhân còn thiếu và mục tiêu chưa được xác nhận được ghi rõ; đây không phải điểm chất lượng đã thẩm định hoặc mục tiêu đã được thành viên chốt.

## Quy ước đo

- `Số cuboid` là số dòng dữ liệu trong snapshot nêu tên, không tính dòng tiêu đề. Chỉ số này đo quy mô snapshot, không đo độ chính xác.
- Số dòng giữa các vai trò hoặc giai đoạn khác nhau không mặc nhiên so sánh được. Snapshot tác giả và snapshot K1 thể hiện trạng thái kiểm tra khác nhau.
- `Chi phí hiệu chỉnh` của Quang là chỉ số edit-cost đã ghi nhận cho lượt tác giả L4; không so với vòng khác nếu chưa xác nhận cùng định nghĩa và phạm vi.
- Không suy ra điểm Gold hay tỷ lệ chất lượng từ cờ heuristic, số cuboid trong snapshot hoặc kết quả kiểm thử phần mềm.
- Riêng L4, danh sách **117 cue rows** và ma trận **138 coverage rows** là hai tập đo khác nhau. Ma trận coverage có 138 bản ghi theo đối tượng, gồm 28 `AMBIGUOUS` và 110 `NOT_REVIEWED`. Danh sách cue có 117 bản ghi gợi ý cần rà soát. Không cộng hai tập, không giả định chúng ánh xạ 1:1 và không coi chênh lệch số lượng là mâu thuẫn. Chưa có đối chiếu từng bản ghi để khẳng định quan hệ giữa hai tập.

## Bằng chứng vòng 1 theo thành viên

### Nguyễn Cao Ngọc Đức — tác giả L1; K1 L4; K2 L3

- **Công việc có bằng chứng:** Snapshot tác giả L1 `r1_L1_T.csv` có 123 cuboid trên sáu frame; snapshot K1 L1 `r1_L1_K1.csv` có 121 cuboid trên sáu frame. Cả hai có trên `origin/main`. Lịch sử GitHub có PR bàn giao tác giả L1 #3 và commit K1 sau đó. Bộ snapshot chính thức hiện có chưa thấy `r1_L4_K1.csv` hoặc `r1_L3_K2.csv`.
- **Số liệu vòng 1:** đầu ra tác giả L1 là 123; đầu ra K1 L1 là 121. Đây là số đếm của hai đầu ra riêng biệt, không phải thước đo lỗi ghép cặp. Trong bộ snapshot chính đang kiểm tra chưa có dòng audit và số lỗi đã xác nhận.
- **Điểm cần cải thiện theo bằng chứng:** thiếu đầu ra/audit bàn giao K1 L4 và K2 L3 trong repo hiện tại. Đây là khoảng trống bằng chứng bàn giao, không chứng minh rằng lượt kiểm chưa diễn ra.
- **Hành động cải thiện:** bổ sung các tệp xuất K1/K2 và audit từng lỗi; thống nhất mẫu số audit trước khi báo cáo một tỷ lệ lỗi có thể so sánh.
- **Mục tiêu vòng 2:** chưa có mục tiêu số được thành viên xác nhận.
- **Nguồn:** `ket-qua/snapshots/r1_L1_T.csv`, `ket-qua/snapshots/r1_L1_K1.csv`; các commit `11acfd7`, `2c7c3a4` trên `origin/main`; PR #3.

### Trần Thọ Lâm — tác giả L2; K1 L1; K2 L4; điều phối bằng chứng/snapshot

- **Công việc có bằng chứng:** `r1_L2_T.csv` có trên `origin/main` với 27 cuboid, sáu frame. Bộ snapshot chính hiện chưa có K1/K2 L2 hoặc K2 L4. Có snapshot K1 L1, nhưng bản thân snapshot không xác định người thực hiện.
- **Số liệu vòng 1:** đầu ra tác giả L2 có 27 cuboid. Chưa có số lỗi hoặc mẫu số audit tương thích để so sánh.
- **Điểm cần cải thiện theo bằng chứng:** gói snapshot/audit chính thức trong repo chưa đầy đủ, nên chưa thể đánh giá đầy đủ chuỗi kiểm chéo và mức hoàn tất điều phối từ các tệp hiện có.
- **Hành động cải thiện:** đưa các snapshot kiểm chéo và audit được giao lên repo; đối chiếu lịch, session và audit với frame/task/job bàn giao thực tế.
- **Mục tiêu vòng 2:** chưa có mục tiêu số được thành viên xác nhận; không suy ra tỷ lệ lỗi từ số cuboid.
- **Nguồn:** `ket-qua/snapshots/r1_L2_T.csv`; cây `origin/main` tại `f989a1c`.

### Lê Trung Tá — tác giả L3; K1 L2; K2 L1; đánh giá script

- **Công việc có bằng chứng:** `r1_L3_T.csv` có trên `origin/main`, gồm 43 cuboid trên `s03f00`–`s03f05`. Các đầu ra K1 L2, K2 L1 và đánh giá script được giao chưa thấy trong bộ snapshot chính đang kiểm tra. Rà soát offline riêng của Quang ghi nhận 18 cue heuristic E3/R_SIZE trên 43 hộp; đây là gợi ý rà soát, không phải lỗi đã xác nhận hoặc kết quả audit của Tá.
- **Số liệu vòng 1:** đầu ra tác giả L3 có 43 cuboid; cue heuristic offline là 18/43 (41,9%), không phải tỷ lệ lỗi. Chưa có kết quả precision/recall kèm tử số và mẫu số trong các tệp repo chính được kiểm tra.
- **Điểm cần cải thiện theo bằng chứng:** thiếu đầu ra K1/K2 và đánh giá script được giao trong bộ tệp GitHub hiện có, nên chưa xác lập được chuỗi kiểm chéo đầy đủ.
- **Hành động cải thiện:** bổ sung snapshot/audit được giao và đánh giá script với số dương tính thật/giả đã xác minh cùng mẫu số; không tinh chỉnh luật từ các cờ chưa được phân xử.
- **Mục tiêu vòng 2:** chưa có mục tiêu số được thành viên xác nhận; cần chốt thước đo audit so sánh được sau khi bổ sung baseline.
- **Nguồn:** `ket-qua/snapshots/r1_L3_T.csv`; bản rà soát offline riêng `local/quang-day24/L3_K1_offline_review.md` (không nộp).

### Nguyễn Thanh Quang — tác giả L4; K1 L3; K2 L2; tổng hợp báo cáo

- **Công việc có bằng chứng:** prelabel L4 `r0_L4.csv` có 151 cuboid. Snapshot tác giả trước lượt xử lý này có 138 cuboid; đã xóa 13 false positive có bằng chứng, sau đó kiểm tra trực tiếp ba đối tượng ưu tiên và xác nhận thêm một false positive: s04f00 ID 14. CVAT API readback sau khi xóa còn 137 cuboid. Chi phí hiệu chỉnh lũy kế là 4,2 theo quy ước 0,3 mỗi hộp xóa. s04f03 ID 95/96 đã được kiểm tra bằng cam01/cam03/cam06 và LiDAR, nhưng chưa đủ căn cứ để kết luận là cùng một xe; giữ nguyên cả hai trong CVAT. Rà soát offline L3 K1 bao phủ 43 hộp; chưa xác nhận lỗi nào và không tạo snapshot/audit K1 chính thức vì task/job CVAT của Tá không có trên máy này.
- **Số liệu vòng 1:** 151 prelabel → 137 cuboid hiện tại trong CVAT; 14 false positive đã xác nhận bị xóa; không có hộp thêm hoặc chỉnh hình học ở lượt xử lý này. Chi phí hiệu chỉnh lũy kế 4,2. Snapshot chính thức `r1_L4_T.csv` trong repo hiện vẫn là bản 138 hộp trước lượt xử lý; chưa coi bộ mới là snapshot bàn giao vì review L4 còn tiếp tục. Không dùng chi phí hiệu chỉnh làm thước đo cải thiện giữa vòng vì chưa có baseline cùng định nghĩa.
- **Giới hạn rà soát L4:** trong 138 hộp trước lượt xử lý này, ba hộp đã được xem trực tiếp qua nhiều camera và LiDAR; ID 14 được xử lý, còn cặp ID 95/96 cần người phân xử. Occlusion chưa được xác minh đầy đủ cho 137 hộp còn lại. Ma trận coverage trước lượt này ghi 28 `AMBIGUOUS` và 110 `NOT_REVIEWED` trên 138 bản ghi; danh sách 117 cue rows là tập gợi ý riêng, không cộng với coverage. Nhật ký quét sáu frame vẫn chỉ đạt độ phủ một phần. CVAT API hiện phản hồi; Task 1 / Job 1 có trạng thái annotation, không có người nhận.
- **Hành động cải thiện:** rà từng đối tượng bằng camera và LiDAR trong task chính thức; phân xử từng cue, kiểm tra occlusion từng hộp, lưu bằng chứng cho quyết định sửa/giữ rồi mới xuất snapshot và audit bàn giao.
- **Đề xuất mục tiêu định lượng vòng 2 — chờ Quang xác nhận trước khi áp dụng:** (1) rà và ghi kết quả cho 138/138 bản ghi đối tượng trong ma trận coverage; (2) phân xử và ghi disposition cho 117/117 cue rows; (3) kiểm tra occlusion cho toàn bộ hộp còn lại trước khi khóa v1. Đây là mục tiêu độ bao phủ quy trình, không phải cam kết độ chính xác. Chưa đề xuất tỷ lệ lỗi mục tiêu vì chưa có baseline audit đã phân xử.
- **Nguồn:** `r0_L4.csv`, snapshot `r1_L4_T.csv` trong repo (138 hộp trước lượt mới); CVAT API readback riêng (137 hộp sau xử lý); PR #2, ghi chú bàn giao và bằng chứng trong `local/quang-day24/final-review-20261210/priority-review-20261210/` (không nộp).

### Đặng Anh Tuyền — QC5 và báo cáo QC

- **Công việc có bằng chứng:** phân công nhóm là QC5 và báo cáo QC. PR #4 hiện bao gồm dọn các tệp hỗ trợ không dùng và `ket-qua/member_report_v0.md`; phần mô tả PR trước đây còn ghi chỉ có cleanup. Nội dung PR ghi nhận 20/20 unit test và `git diff --check` đạt trước khi bổ sung báo cáo. Trong cây `origin/main` đang kiểm tra chưa có sổ mẫu QC5, kết quả quét frame, quyết định, so sánh Gold hoặc số lỗi QC đã xác nhận.
- **Số liệu vòng 1:** chưa có số lượng hoặc tỷ lệ lỗi QC5. Kết quả 20/20 là kiểm tra phần mềm, không phải chỉ số chất lượng nhãn.
- **Điểm cần cải thiện theo bằng chứng:** chưa có bằng chứng QC để đánh giá độ phủ mẫu hoặc chất lượng nhãn.
- **Hành động cải thiện:** công bố hồ sơ lấy mẫu/quét QC5 được giao và các quyết định dựa trên bằng chứng đối với snapshot vòng 2 đã khóa.
- **Mục tiêu vòng 2:** chưa có mục tiêu số được thành viên xác nhận; cần báo cáo quota, mẫu số và lỗi đã xác nhận theo kế hoạch nhóm.
- **Nguồn:** `TEAM.md`, PR #4; cây `origin/main` tại `f989a1c`.

## Mức độ sẵn sàng

Bản v0 ghi lại baseline trước vòng 2 hiện có và chỉ rõ bằng chứng còn thiếu; không xác nhận mọi nhiệm vụ đã xong. Đây chưa phải baseline đo lường đầy đủ. Cần bổ sung các snapshot/audit bàn giao còn thiếu, thu mục tiêu do từng thành viên xác nhận, duyệt guideline/đề xuất thay đổi trước vòng 2 và hoàn tất kế hoạch QC trước khi khóa mục tiêu hoặc tuyên bố cải thiện theo rubric. Không tự tạo kết quả Gold, số liệu vòng 2, precision/recall hoặc điểm chất lượng cá nhân.
