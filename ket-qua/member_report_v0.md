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

- **Công việc có bằng chứng:** Prelabel L4 `r0_L4.csv` có 151 cuboid; snapshot tác giả đã khóa `r1_L4_T.csv` có 138. Lịch sử CVAT có 14 lần xóa false positive đã được ghi nhận; readback live hiện tại còn 137 cuboid trên đúng sáu frame sau khi s04f00 ID 14 bị xóa. Lượt tiếp tục ngày 10-12-2026 xác thực lại Task 1 / Job 1, tạo backup mới trước rà soát và xuất snapshot readback riêng `ket-qua/snapshots/L4_T_continuation_checkpoint_20261210.csv` (SHA-256 `84A866F56F6E9302855BE769D24305A1A1099D7030C17D4189CF29204F5DBB32`). Snapshot `r1_L4_T.csv` đã khóa không bị ghi đè.
- **Kết quả rà soát mới:** Đã xem overview camera đa góc và BEV của sáu frame; đối chiếu ma trận cũ với live ID để loại ID 14 đã vắng. Tạo coverage continuation 137 dòng với crop camera, LiDAR top/side/front, số điểm trong hộp, thống kê ground/PCA và cue mới cho từng ID. Chạy lại checker trên live hiện tại ghi 158 cue rows thuộc 116 cuboid; 117 cuboid có cue trong ma trận cũ giảm còn 116 vì ID 14 không còn trong task. Các cue là cảnh báo cần phân xử, không phải lỗi đã xác nhận. Không có chỉnh sửa mới đủ căn cứ trong lượt này nên không thay đổi annotation.
- **Ca cần phân xử:** s04f03 ID 95/96 được xem lại qua crop camera và BEV/LiDAR; cả hai cùng phủ vùng một xe tối sau lan can, chỉ có 17 và 10 điểm LiDAR, nên chưa xác định chắc một hay hai xe hoặc hộp nào đúng hơn. Giữ nguyên cả hai. Coverage continuation ghi rõ mọi trường hợp chưa phân xử; không đánh dấu PASS. Sáu frame đã được quét ở mức overview, nhưng rà soát bỏ sót vật thể và false positive chưa hoàn tất đến mức bàn giao; 13 candidate model-only đã được đưa vào camera crop theo vị trí dự đoán và đối chiếu mật độ điểm lân cận LiDAR; chưa candidate nào đủ bằng chứng để thêm. pred-18 s04f00 nằm cạnh xe đạp không có người; pred-26 s04f05 gần Pedestrian ID 141 nên cần kiểm tra trùng. Các lead còn lại cũng giữ mở; quét toàn cảnh 50 m chưa hoàn tất. Occlusion và toàn bộ heading/tâm/kích thước/đáy chưa được adjudicate đầy đủ cho từng cuboid.
- **Trạng thái:** L4 vẫn đang rà soát, chưa sẵn sàng khóa/bàn giao. Snapshot continuation và bảng coverage mới là checkpoint readback; không thay thế snapshot r1 đã khóa. Chi phí hiệu chỉnh lũy kế được ghi trong hồ sơ trước là 4,2; lượt tiếp tục này không thêm/xóa/chỉnh hình học nên chi phí không đổi. Không suy diễn chỉ số chính xác từ cue hoặc số lượng hộp.
- **Hành động tiếp theo:** Hoàn tất adjudication từng cuboid và 158 cue hiện hành; xác minh occlusion, rà 13 candidate cùng cảnh để tìm missing/false positive; phân xử ID 95/96; chỉ sau đó mới khóa snapshot bàn giao.
- **Nguồn:** `r0_L4.csv`, `r1_L4_T.csv`; CVAT Task 1 / Job 1 readback; snapshot continuation, coverage và frame-scan continuation cùng dữ liệu camera/LiDAR riêng trong `local/quang-day24/` (không commit dữ liệu ảnh/đám mây điểm).

### Đặng Anh Tuyền — QC5 và báo cáo QC

- **Công việc có bằng chứng:** phân công nhóm là QC5 và báo cáo QC. PR #4 hiện bao gồm dọn các tệp hỗ trợ không dùng và `ket-qua/member_report_v0.md`; phần mô tả PR trước đây còn ghi chỉ có cleanup. Nội dung PR ghi nhận 20/20 unit test và `git diff --check` đạt trước khi bổ sung báo cáo. Trong cây `origin/main` đang kiểm tra chưa có sổ mẫu QC5, kết quả quét frame, quyết định, so sánh Gold hoặc số lỗi QC đã xác nhận.
- **Số liệu vòng 1:** chưa có số lượng hoặc tỷ lệ lỗi QC5. Kết quả 20/20 là kiểm tra phần mềm, không phải chỉ số chất lượng nhãn.
- **Điểm cần cải thiện theo bằng chứng:** chưa có bằng chứng QC để đánh giá độ phủ mẫu hoặc chất lượng nhãn.
- **Hành động cải thiện:** công bố hồ sơ lấy mẫu/quét QC5 được giao và các quyết định dựa trên bằng chứng đối với snapshot vòng 2 đã khóa.
- **Mục tiêu vòng 2:** chưa có mục tiêu số được thành viên xác nhận; cần báo cáo quota, mẫu số và lỗi đã xác nhận theo kế hoạch nhóm.
- **Nguồn:** `TEAM.md`, PR #4; cây `origin/main` tại `f989a1c`.

## Mức độ sẵn sàng

Bản v0 ghi lại baseline trước vòng 2 hiện có và chỉ rõ bằng chứng còn thiếu; không xác nhận mọi nhiệm vụ đã xong. Đây chưa phải baseline đo lường đầy đủ. Cần bổ sung các snapshot/audit bàn giao còn thiếu, thu mục tiêu do từng thành viên xác nhận, duyệt guideline/đề xuất thay đổi trước vòng 2 và hoàn tất kế hoạch QC trước khi khóa mục tiêu hoặc tuyên bố cải thiện theo rubric. Không tự tạo kết quả Gold, số liệu vòng 2, precision/recall hoặc điểm chất lượng cá nhân.
