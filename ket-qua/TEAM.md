# TEAM · Day 24

> Cập nhật phạm vi theo yêu cầu Đặng Anh Tuyền: không làm/nộp `present.pdf` trong gói đang hoàn thiện. Các họ tên và vai phân công bên dưới được giữ nguyên; nhật ký ngoại tuyến ghi rõ thao tác trợ lý, không thay thế xác nhận tham gia của thành viên.

- Mã nhóm: DangAnhTuyen
- Lớp: L23

## Thành viên và phạm vi

| Mã sinh viên | Họ tên | Phụ trách |
| --- | --- | --- |
| 2A202603039 | Đặng Anh Tuyền | Nghiệm thu QC5 và báo cáo QC |
| 2A202603178 | Nguyễn Cao Ngọc Đức | Tác giả L1, guideline |
| 2A202603025 | Trần Thọ Lâm | Tác giả L2, lịch và tổng hợp audit/snapshot |
| 2A202603213 | Lê Trung Tá | Tác giả L3, script kiểm lỗi |
| 2A202603083 | Nguyễn Thanh Quang | Tác giả L4, tổng hợp báo cáo; slide làm sau |

Phân công: 4 người đánh nhãn, mỗi người 6 frame, tổng 24 frame khác nhau từ `Data-VF/` đang có trong repo. Tuyền làm QC riêng, không có phần tác giả L5. Cách tách người QC khỏi lịch tác giả cần được Coach thống nhất vì lịch chuẩn của bài gắn mỗi thành viên với một phần 6 frame.

## Frame cụ thể của từng người — không trùng phần tác giả

Danh sách dưới được chọn từ dữ liệu local theo yêu cầu chia việc, **không phải danh sách Coach đã xác nhận**. Nếu Coach cấp danh sách bắt buộc hoặc frame bẫy riêng, Lâm cập nhật đồng thời bảng này, file frame và hai lịch trước khi làm; không tự coi các frame dưới là frame bẫy.

| Phần | Người đánh nhãn | Thư mục dữ liệu | Đúng 6 mã frame cần làm |
| --- | --- | --- | --- |
| L1 | Nguyễn Cao Ngọc Đức | `Data-VF/sequence_01/` | `s01f00`, `s01f01`, `s01f02`, `s01f03`, `s01f04`, `s01f05` |
| L2 | Trần Thọ Lâm | `Data-VF/sequence_02/` | `s02f00`, `s02f01`, `s02f02`, `s02f03`, `s02f04`, `s02f05` |
| L3 | Lê Trung Tá | `Data-VF/sequence_03/` | `s03f00`, `s03f01`, `s03f02`, `s03f03`, `s03f04`, `s03f05` |
| L4 | Nguyễn Thanh Quang | `Data-VF/sequence_04/` | `s04f00`, `s04f01`, `s04f02`, `s04f03`, `s04f04`, `s04f05` |

**Quy tắc mã frame:** theo `scripts/checks_starter.py`, `s01f00` là tệp BIN ở vị trí 0 khi sắp tên tăng dần trong `sequence_01/lidar/`; số frame bắt đầu từ **00**. Không lấy thứ tự hiển thị tùy ý trong Explorer và không dùng số frame CVAT thay mã này nếu chưa đối chiếu.

### Đối chiếu mã frame với tệp dữ liệu gốc

Đường dẫn BIN là `Data-VF/<sequence>/lidar/<tên tệp>` theo bảng dưới. Ảnh camera nằm ở `Data-VF/<sequence>/cameras/<camera>/<timestamp>.*`, cùng timestamp với tên BIN. Đã kiểm tra 24 BIN tồn tại và mỗi frame có 7 ảnh cùng timestamp trong các thư mục `cam01`, `cam03`, `cam05`, `cam06`, `cam07`, `cam08`, `cam09`.

| Người / phần | Mã frame | Sequence | Tệp BIN |
| --- | --- | --- | --- |
| Đức / L1 | `s01f00` | `sequence_01` | `1616442581800.bin` |
| Đức / L1 | `s01f01` | `sequence_01` | `1616442582799.bin` |
| Đức / L1 | `s01f02` | `sequence_01` | `1616442583800.bin` |
| Đức / L1 | `s01f03` | `sequence_01` | `1616442584800.bin` |
| Đức / L1 | `s01f04` | `sequence_01` | `1616442585800.bin` |
| Đức / L1 | `s01f05` | `sequence_01` | `1616442586799.bin` |
| Lâm / L2 | `s02f00` | `sequence_02` | `1616618393500.bin` |
| Lâm / L2 | `s02f01` | `sequence_02` | `1616618394500.bin` |
| Lâm / L2 | `s02f02` | `sequence_02` | `1616618395501.bin` |
| Lâm / L2 | `s02f03` | `sequence_02` | `1616618396500.bin` |
| Lâm / L2 | `s02f04` | `sequence_02` | `1616618397499.bin` |
| Lâm / L2 | `s02f05` | `sequence_02` | `1616618398500.bin` |
| Tá / L3 | `s03f00` | `sequence_03` | `1616618310000.bin` |
| Tá / L3 | `s03f01` | `sequence_03` | `1616618310999.bin` |
| Tá / L3 | `s03f02` | `sequence_03` | `1616618312000.bin` |
| Tá / L3 | `s03f03` | `sequence_03` | `1616618313000.bin` |
| Tá / L3 | `s03f04` | `sequence_03` | `1616618313999.bin` |
| Tá / L3 | `s03f05` | `sequence_03` | `1616618327499.bin` |
| Quang / L4 | `s04f00` | `sequence_04` | `1616617910499.bin` |
| Quang / L4 | `s04f01` | `sequence_04` | `1616617911499.bin` |
| Quang / L4 | `s04f02` | `sequence_04` | `1616617912500.bin` |
| Quang / L4 | `s04f03` | `sequence_04` | `1616617913500.bin` |
| Quang / L4 | `s04f04` | `sequence_04` | `1616617914999.bin` |
| Quang / L4 | `s04f05` | `sequence_04` | `1616617916000.bin` |

### Tránh sửa đè dữ liệu

- Mỗi tác giả tạo/dùng task riêng cho L1, L2, L3 hoặc L4, chỉ nạp đúng 6 frame của mình; không nạp toàn bộ sequence 60 frame. Ghi task/job ID vào `session.md`.
- Các frame từ `f06` trở đi trong sequence 01–04 và toàn bộ `sequence_05` chưa được giao trong phương án này; không tự làm thêm hoặc đổi frame mà chưa cập nhật lịch.
- K1/K2 kiểm đúng task của tác giả theo lịch, lần lượt từng người; không tạo bản nhãn song song rồi ghi đè lên task chính. Lưu và xuất snapshot trước mỗi lần bàn giao.
- Chỉ Lâm sửa các file lịch và audit tổng hợp; từng người kiểm gửi dòng audit cho Lâm để nhập. Mỗi người sửa các báo cáo thuộc trách nhiệm của mình, Tuyền sửa hồ sơ QC.
- Tuyền không gán nhãn thêm 6 frame riêng; kiểm mẫu trên bộ cuối của L1–L4. Dữ liệu BIN/camera giữ local, không đưa vào fork.

## Lịch kiểm chéo

T là tác giả, K1 và K2 là hai người kiểm khác nhau. Vòng 2 giữ tác giả/frame và đổi K1/K2. Thứ tự bàn giao trong từng vòng là T → K1 → K2, kiểm ngay trên máy tác giả. Lịch dùng họ tên đầy đủ theo thứ tự Nguyễn Cao Ngọc Đức, Trần Thọ Lâm, Lê Trung Tá, Nguyễn Thanh Quang.

| Phần việc | T | K1 vòng 1 | K2 vòng 1 | K1 vòng 2 | K2 vòng 2 |
| --- | --- | --- | --- | --- | --- |
| L1 | Nguyễn Cao Ngọc Đức | Trần Thọ Lâm | Lê Trung Tá | Lê Trung Tá | Trần Thọ Lâm |
| L2 | Trần Thọ Lâm | Lê Trung Tá | Nguyễn Thanh Quang | Nguyễn Thanh Quang | Lê Trung Tá |
| L3 | Lê Trung Tá | Nguyễn Thanh Quang | Nguyễn Cao Ngọc Đức | Nguyễn Cao Ngọc Đức | Nguyễn Thanh Quang |
| L4 | Nguyễn Thanh Quang | Nguyễn Cao Ngọc Đức | Trần Thọ Lâm | Trần Thọ Lâm | Nguyễn Cao Ngọc Đức |

## Thứ tự thực hiện chung

Các đường dẫn hồ sơ dưới đây nằm trong `ket-qua/`, trừ khi ghi rõ đường dẫn từ gốc repo. Chưa có giờ hạn cụ thể: làm theo các mốc bàn giao dưới đây, không tự coi công việc đã hoàn thành khi chưa có dữ liệu.

| Mốc | Việc phải xong | Người nhận tiếp |
| --- | --- | --- |
| 1. Chuẩn bị | Lâm chốt 24 frame và lịch; Đức chốt guideline v0; 4 tác giả kiểm task/pre-label và xuất r0. | 4 người đánh nhãn |
| 2. Vòng 1 | Mỗi phần hoàn thành T → K1 → K2, có snapshot và audit. Lâm gom hồ sơ; Tá đánh giá script. | Đức, Tá, Quang |
| 3. Trước vòng 2 | Chốt đề xuất đã duyệt, guideline v1, script dùng chung; mỗi người gửi số vòng 1 và mục tiêu cải thiện. | 4 người đánh nhãn |
| 4. Vòng 2 | Đổi K1/K2 theo lịch; chạy cổng QC trước mỗi lần bàn giao; xuất đủ snapshot và đo lại chỉ số. | Lâm tổng hợp, Tuyền nhận QC |
| 5. Nghiệm thu | Khóa bộ v1; Tuyền lấy mẫu, quét frame và lập quyết định từ bằng chứng thật. | Cả nhóm xử lý theo quyết định |
| 6. Làm sau | Khi có QC và số Gold, Quang hoàn thiện báo cáo Gold và PDF 5 slide. | Kiểm hồ sơ cuối và nộp |

Các phần việc có thể chạy song song; trong cùng một phần, K1 chỉ bắt đầu sau khi T lưu/xuất xong, K2 chỉ bắt đầu sau K1. Không cần đợi toàn bộ các phần khác nếu đầu vào của lượt mình đã đủ.

## 1. Nguyễn Cao Ngọc Đức — 2A202603178

**Phụ trách chính:** tác giả L1 và guideline chung.

- [ ] Trước vòng 1: nhận 6 frame L1 từ Lâm; ghi task/job tương ứng; kiểm task đúng frame, có camera và pre-label đúng phần việc. Xuất `snapshots/r0_L1.csv`.
- [ ] Viết `guideline_v0.md` tối đa 1 trang, có ít nhất 5 Rule ID đo được; nêu cách kiểm hướng, đáy, kích thước, tâm và phạm vi gán/bỏ sót. Bàn giao cho cả nhóm trước khi sửa nhãn.
- [ ] Vòng 1 — tác giả: sửa nhãn L1 theo guideline, lưu và xuất `snapshots/r1_L1_T.csv`; bàn giao L1 cho Lâm kiểm K1.
- [ ] Vòng 1 — kiểm chéo: làm K1 của L4 sau Quang, xuất `r1_L4_K1.csv` rồi giao Lâm; làm K2 của L3 sau Quang, xuất `r1_L3_K2.csv`. Ghi audit từng lỗi vào mẫu vòng 1 và gửi Lâm.
- [ ] Sau vòng 1: gom đề xuất trong `cr_form.csv`, ghi bằng chứng và trạng thái duyệt; cập nhật `guideline_v1.md` chỉ từ đề xuất đã duyệt, changelog dẫn đúng mã đề xuất. Bàn giao v1 cho cả nhóm.
- [ ] Gửi Quang số liệu điểm yếu của mình, hành động và mục tiêu trước vòng 2.
- [ ] Vòng 2 — tác giả: làm L1, chạy script trước bàn giao, xuất `r2_L1_T.csv` rồi giao Tá.
- [ ] Vòng 2 — kiểm chéo: làm K1 của L3 sau Tá, xuất `r2_L3_K1.csv` rồi giao Quang; làm K2 của L4 sau Lâm, xuất `r2_L4_K2.csv`. Gửi audit và kết quả cổng QC cho Lâm.
- [ ] Gửi Quang số đo sau vòng 2; giao Tuyền guideline v1 đã khóa để nghiệm thu.

**Hoàn thành khi:** các lượt được giao có snapshot/audit đủ; guideline v0/v1 và CR truy được bằng chứng, không còn thay đổi quy tắc chưa duyệt.

## 2. Trần Thọ Lâm — 2A202603025

**Phụ trách chính:** tác giả L2, quản lý lịch và hồ sơ snapshot/audit.

- [ ] Dùng đúng 24 frame trong bảng phân chia ở trên, lưu theo thứ tự L1 → L2 → L3 → L4 vào `local/frames.txt`. Nếu Coach cấp danh sách khác, cập nhật toàn bộ phân chia trước khi làm. Tạo `schedule.csv`, `schedule_r2.csv` bằng lệnh ở cuối file, ghi SHA256 và bảng phần việc/task/job vào `session.md`.
- [ ] Gửi từng người 6 frame của họ và lịch kiểm. Nhận mẫu audit từ `templates/audit_log_r1.csv`, `templates/audit_log_r2.csv`; dùng họ tên đầy đủ nhất quán với lịch, thống nhất cách ghi ID, mức lỗi, bằng chứng.
- [ ] Kiểm task/pre-label L2 và xuất `snapshots/r0_L2.csv`.
- [ ] Vòng 1 — tác giả: làm L2, xuất `r1_L2_T.csv` rồi giao Tá.
- [ ] Vòng 1 — kiểm chéo: làm K1 của L1 sau Đức, xuất `r1_L1_K1.csv` rồi giao Tá; làm K2 của L4 sau Đức, xuất `r1_L4_K2.csv`. Tự ghi audit các lượt mình kiểm.
- [ ] Gom snapshot và audit vòng 1 của cả 4 phần; kiểm frame, tên tệp, ID hộp và lượt kiểm. Lưu `audit_log_r1.csv`, chạy checkpoint `round-1`; bàn giao bộ đủ cho Tá đánh giá script và Quang tổng hợp số liệu.
- [ ] Gửi Quang số liệu điểm yếu, hành động và mục tiêu cá nhân trước vòng 2.
- [ ] Vòng 2 — tác giả: làm L2, chạy script, xuất `r2_L2_T.csv` rồi giao Quang.
- [ ] Vòng 2 — kiểm chéo: làm K1 của L4 sau Quang, xuất `r2_L4_K1.csv` rồi giao Đức; làm K2 của L1 sau Tá, xuất `r2_L1_K2.csv`. Ghi audit và kết quả cổng QC.
- [ ] Gom `audit_log_r2.csv` và đủ snapshot hai vòng; gửi Quang số đo cá nhân sau vòng 2. Khóa 4 CSV cuối K2 cùng lịch/guideline v1, ghi mốc commit hoặc mã băm rồi bàn giao Tuyền.

**Hoàn thành khi:** đủ 28 snapshot (mỗi phần 1 r0 + 3 vòng 1 + 3 vòng 2), hai lịch và hai audit; không thiếu phần L1–L4, không lẫn frame và không ghi đè lịch sử.

## 3. Lê Trung Tá — 2A202603213

**Phụ trách chính:** tác giả L3 và script kiểm lỗi.

- [ ] Nhận frame L3, kiểm task/pre-label và xuất `snapshots/r0_L3.csv`.
- [ ] Chép `scripts/checks_starter.py` từ gốc repo thành `ket-qua/checks.py`; phát triển ít nhất 6 luật `rule_*` để đáp ứng rubric. Mỗi luật có mục đích, ngưỡng và mã lỗi rõ ràng, thống nhất guideline.
- [ ] Vòng 1 — tác giả: làm L3, xuất `r1_L3_T.csv` rồi giao Quang.
- [ ] Vòng 1 — kiểm chéo: làm K1 của L2 sau Lâm, xuất `r1_L2_K1.csv` rồi giao Quang; làm K2 của L1 sau Lâm, xuất `r1_L1_K2.csv`. Gửi audit cho Lâm.
- [ ] Khi nhận đủ hồ sơ vòng 1 từ Lâm: chạy `script_eval.py` cho toàn lịch, lưu `flags_eval_r1.csv`, `script_eval_r1.json` và viết `script_report.md`.
- [ ] Báo precision/recall kèm tử số, mẫu số; giữ `null` nếu không tính được và giải thích. Cờ chưa khớp audit cần xem đúng snapshot bằng BEV trước khi kết luận cờ nhầm. Ca tự tạo phải tách khỏi số đo thật.
- [ ] Trước vòng 2: bàn giao script và cách chạy cho cả nhóm; gửi Quang điểm yếu, hành động và mục tiêu cá nhân. Không tự đổi ngưỡng/quy tắc ngoài quy trình duyệt.
- [ ] Vòng 2 — tác giả: làm L3, chạy script, xuất `r2_L3_T.csv` rồi giao Đức.
- [ ] Vòng 2 — kiểm chéo: làm K1 của L1 sau Đức, xuất `r2_L1_K1.csv` rồi giao Lâm; làm K2 của L2 sau Quang, xuất `r2_L2_K2.csv`. Gửi audit và kết quả cổng QC cho Lâm.
- [ ] Chạy đánh giá vòng 2 với `schedule_r2.csv`, lưu `flags_eval_r2.csv`, `script_eval_r2.json`; cập nhật báo cáo so sánh hai vòng và gửi Quang số đo cá nhân sau vòng 2.

**Hoàn thành khi:** đủ lượt nhãn/kiểm; script chạy được trên dữ liệu thật, có ít nhất 6 luật và báo cáo đánh giá hai vòng, có bằng chứng dùng cổng QC.

## 4. Nguyễn Thanh Quang — 2A202603083

**Phụ trách chính:** tác giả L4 và tổng hợp báo cáo. **Chưa làm slide ở giai đoạn đánh nhãn.**

- [ ] Nhận frame L4, kiểm task/pre-label và xuất `snapshots/r0_L4.csv`.
- [ ] Vòng 1 — tác giả: làm L4, xuất `r1_L4_T.csv` rồi giao Đức.
- [ ] Vòng 1 — kiểm chéo: làm K1 của L3 sau Tá, xuất `r1_L3_K1.csv` rồi giao Đức; làm K2 của L2 sau Tá, xuất `r1_L2_K2.csv`. Gửi audit cho Lâm.
- [ ] Sau vòng 1: nhận số liệu của từng thành viên, viết `member_report_v0.md` gồm công việc đã làm, điểm yếu có số, hành động, chỉ số/đơn vị/cơ sở so sánh và mục tiêu chốt trước vòng 2. Tự cung cấp cùng bộ thông tin cho phần mình; Tuyền cung cấp thông tin công việc QC và ghi rõ chỉ số nào chưa có dữ liệu.
- [ ] Vòng 2 — tác giả: làm L4, chạy script, xuất `r2_L4_T.csv` rồi giao Lâm.
- [ ] Vòng 2 — kiểm chéo: làm K1 của L2 sau Lâm, xuất `r2_L2_K1.csv` rồi giao Tá; làm K2 của L3 sau Đức, xuất `r2_L3_K2.csv`. Gửi audit và kết quả cổng QC cho Lâm.
- [ ] Nhận số đo sau vòng 2, viết `member_report_v1.md`, đối chiếu cùng định nghĩa và đơn vị; ghi rõ thay đổi vai/phạm vi, không tự điền số thiếu. Tính mức đạt mục tiêu theo `RUBRIC.md`.
- [ ] Làm sau: nhận báo cáo QC từ Tuyền và số Gold do Coach công bố để viết `gold_report.md`; không tự tạo Gold hoặc dùng Gold ngoài buổi.
- [ ] Cuối cùng mới làm `present.pdf` đủ 5 slide: phạm vi/quy trình; lỗi vòng 1; luật và cải tiến; kết quả vòng 2; QC và Gold. Mỗi kết luận có số liệu; không chèn camera/CVAT/BEV vào PDF công khai.
- [ ] Khi hồ sơ đã đủ, chạy checkpoint `submit`, soát danh sách tệp chuẩn bị nộp theo `SUBMISSION.md`.

**Hoàn thành trước QC khi:** nhãn/kiểm xong, số liệu và hai báo cáo thành viên đủ để Tuyền sử dụng. **Hoàn thành cuối khi:** bổ sung Gold và 5 slide sau khi có kết quả thật.

## 5. Đặng Anh Tuyền — 2A202603039

**Phụ trách chính:** kiểm nghiệm thu và viết báo cáo QC; không nhận phần tác giả trong phương án này.

- [ ] Trong lúc các bạn đánh nhãn: đọc luật tại `docs/qc5.html` và mục QC5 của `docs/lab-day24.html`; chuẩn bị `qc5.csv`, `qc5-frames.csv` từ mẫu trong `docs/`. Chuẩn bị dàn ý `decision.md`, chưa điền số hay kết luận nghiệm thu.
- [ ] Nhận từ Lâm 4 snapshot `r2_L1_K2.csv` đến `r2_L4_K2.csv`, lịch vòng 2, audit và thông tin task/job/frame; nhận guideline v1 từ Đức và kết quả script từ Tá.
- [ ] Đối chiếu phạm vi, phiên bản, mốc commit hoặc mã băm. Nếu thiếu đầu vào hoặc các tệp chưa cùng phiên bản, ghi việc cần bổ sung trước khi kiểm.
- [ ] Lập kế hoạch mẫu 60 hộp: dự kiến 15 hộp mỗi phần L1–L4; bảo đảm tối thiểu 10 mỗi phần, tối thiểu 6 hộp thuộc frame bẫy, có Truck/Bus và dải trên 30–50 m nếu tồn tại. Nếu không đủ hộp để đạt hạn ngạch, ghi rõ thiếu và xử lý theo luật QC, không lặp hộp để đủ số.
- [ ] Kiểm từng hộp bằng dữ liệu thực tế; ghi frame, box ID, lớp, khoảng cách, kết quả, mã/mức lỗi, Rule ID, bằng chứng và ca chờ trong `qc5.csv`.
- [ ] Chọn trước danh sách quét có ít nhất 1 frame mỗi phần; có thể quét thêm frame rủi ro/bẫy. Quét đủ danh sách để tìm vật bỏ sót, ghi cả frame sạch và phát hiện vào `qc5-frames.csv` theo mẫu. Xác minh E5 bằng camera/LiDAR, không suy ra chỉ từ các hộp đã có.
- [ ] Tổng hợp số hộp/lỗi, tỷ lệ lỗi chính, số frame đã quét, E5 và ca chờ; nhập `docs/qc5.html` để đối chiếu quyết định.
- [ ] Viết `decision.md` hoặc lưu `qc5.pdf`: phạm vi/phiên bản đã khóa, cách lấy mẫu, độ phủ, số liệu thực tế, quyết định và căn cứ, danh sách cần sửa/kiểm thêm, người ký và thời điểm.
- [ ] Chạy checkpoint `qc`; gửi từng lỗi về tác giả phần tương ứng và gửi tổng hợp QC cho Quang. Nếu có sửa sau khi khóa, ghi rõ phiên bản mới và kiểm lại phạm vi bị ảnh hưởng trước khi ký quyết định mới.
- [ ] Gửi Quang bằng chứng công việc cá nhân đã làm; chỉ báo chỉ số cải thiện khi có hai số đo so sánh được, không tự nhận số liệu đánh nhãn của người khác.

**Hoàn thành khi:** hai CSV đối chiếu được với đúng bộ v1, đạt hoặc giải thích rõ hạn ngạch còn thiếu; báo cáo có quyết định từ bằng chứng thật và việc tiếp theo rõ ràng. Hold/Rework cũng là kết quả nghiệm thu hợp lệ khi đúng căn cứ.

## Đầu ra bắt buộc của mỗi người đánh nhãn

- Dùng đúng 6 frame được giao cho phần L tương ứng, task cuboid Shape và cùng danh sách frame khi tạo pre-label.
- Xuất `r0_L<n>.csv` trước sửa; mỗi vòng xuất lần lượt `r1_L<n>_T.csv`, `r1_L<n>_K1.csv`, `r1_L<n>_K2.csv` và tương tự với tiền tố `r2_`. Lưu ngay sau lượt làm, trước khi bàn giao; không ghi đè snapshot lượt trước.
- Người kiểm tự ghi audit đúng snapshot và ID hộp. Mỗi người gửi điểm yếu có số, hành động và mục tiêu trước vòng 2; đo lại bằng cùng định nghĩa, đơn vị và cơ sở so sánh.
- Vòng 2 chỉ áp dụng đề xuất đã duyệt. Chạy `checks.py` trên bản vừa lưu trước khi bàn giao, ghi số cờ, số cờ đã xử lý và lý do giữ lại.

## Bàn giao cho Tuyền làm QC

1. Lâm gom đủ `r2_L1_K2.csv` đến `r2_L4_K2.csv`, lịch và audit vòng 2. Đức bàn giao guideline v1; cả nhóm khóa phiên bản, ghi mốc commit hoặc mã băm trước lấy mẫu.
2. Tuyền kiểm ít nhất 60 cuboid duy nhất toàn lô, ít nhất 10 cuboid mỗi phần việc, trong đó ít nhất 6 cuboid thuộc frame bẫy. Lấy mẫu Truck/Bus và dải trên 30–50 m nếu có. Các hạn ngạch có thể chồng nhau, không cộng máy móc thành tổng mới.
3. Lập danh sách quét có ít nhất 1 frame mỗi phần việc và quét đủ danh sách để tìm E5; ghi vào `qc5-frames.csv`, tách với mẫu cuboid trong `qc5.csv`. Lấy bằng chứng từ CVAT/camera/LiDAR khi cần; không chỉ dựa vào CSV để kết luận không bỏ sót vật.
4. Dùng `docs/qc5.html` đối chiếu quyết định: lỗi nặng đã xác minh → Rework; lỗi chính trong mẫu trên 5% → Rework; thiếu mẫu, thiếu quét, sai phạm vi hoặc còn ca chờ → Hold. Chỉ Release khi đủ các điều kiện nghiệm thu. Chưa có kết quả thực tế thì để trống số liệu.
5. Chạy `python -m labkit --checkpoint qc`. Quang nhận số QC thật để hoàn thiện slide; Coach so Gold trên đúng bộ CSV v1 đã khóa. PDF công khai chỉ dùng bảng/biểu đồ/sơ đồ, không chèn ảnh camera, ảnh CVAT hoặc ảnh BEV.

## Danh sách tệp bắt buộc khi nộp

Theo `SUBMISSION.md`, hồ sơ nhóm phải nằm trong **`ket-qua/`** trên fork Public. Các ô dưới đây là checklist cần hoàn thành, chưa phải xác nhận tệp đã có. Lâm chép bản `TEAM.md` cuối cùng vào `ket-qua/TEAM.md` trước khi nộp.

| Xong | Đường dẫn từ gốc repo | Người phụ trách | Nội dung tối thiểu / mốc cần có |
| --- | --- | --- | --- |
| [ ] | `ket-qua/TEAM.md` | Lâm | Danh sách thành viên, phân công, vai T/K1/K2 hai vòng; khớp lịch thực tế. |
| [ ] | `ket-qua/session.md` | Lâm | Thông tin phiên làm, SHA256 danh sách frame, phần việc và task/job tương ứng; mốc vòng 1. |
| [ ] | `ket-qua/schedule.csv` | Lâm | Lịch vòng 1: L1–L4, đúng frame và vai; mốc vòng 1. |
| [ ] | `ket-qua/guideline_v0.md` | Đức | Tối đa 1 trang, ít nhất 5 Rule ID đo được; mốc vòng 1. |
| [ ] | `ket-qua/audit_log_r1.csv` | Lâm tổng hợp, từng người kiểm ghi | Đúng cột mẫu, frame/box ID/snapshot, mã lỗi, mức và bằng chứng; mốc vòng 1. |
| [ ] | `ket-qua/schedule_r2.csv` | Lâm | Giữ tác giả/frame, đổi K1/K2; có trước vòng 2. |
| [ ] | `ket-qua/guideline_v1.md` | Đức | Quy tắc đã duyệt và changelog dẫn mã CR; có trước vòng 2, khóa trước QC5. |
| [ ] | `ket-qua/audit_log_r2.csv` | Lâm tổng hợp, từng người kiểm ghi | Đúng mẫu vòng 2, có thông tin cổng QC và xử lý cờ; mốc QC5. |
| [ ] | `ket-qua/checks.py` | Tá | Script chạy được, ít nhất 6 luật để đáp ứng rubric; dùng trong vòng 2, nộp cuối buổi. |
| [ ] | `ket-qua/script_report.md` | Tá | Luật, minh họa, đánh giá hai vòng, precision/recall kèm tử số/mẫu số, giải thích `null` và cờ nhầm; cuối buổi. |
| [ ] | `ket-qua/member_report_v0.md` | Quang tổng hợp, mọi người cung cấp số | Điểm yếu có số, hành động, chỉ số và mục tiêu từng người chốt trước vòng 2. |
| [ ] | `ket-qua/member_report_v1.md` | Quang tổng hợp, mọi người cung cấp số | Số đo sau vòng 2, cơ sở so sánh và mức đạt mục tiêu; cuối buổi. |
| [ ] | `ket-qua/cr_form.csv` | Đức | Đề xuất, Rule ID, bằng chứng, trạng thái và người duyệt; duyệt trước khi áp dụng, nộp cuối buổi. |
| [ ] | `ket-qua/qc5.csv` | Tuyền | Danh sách cuboid lấy mẫu và kết quả kiểm thực tế, đủ hạn ngạch; mốc QC5. |
| [ ] | `ket-qua/qc5-frames.csv` | Tuyền | Danh sách frame đã quét, frame sạch/phát hiện E5/ca chờ và bằng chứng; mốc QC5. |
| [ ] | `ket-qua/decision.md` **hoặc** `ket-qua/qc5.pdf` | Tuyền | Chỉ cần một trong hai: phiên bản lô, số liệu, quyết định Release/Hold/Rework, căn cứ và việc tiếp theo; mốc QC5. |
| [ ] | `ket-qua/gold_report.md` | Quang | Chỉ ghi số Coach công bố trên cùng bộ v1 đã dùng QC; làm sau khi có Gold. |
| [ ] | `ket-qua/present.pdf` | Quang | Đủ 5 slide, kết luận có số; làm sau khi có QC/Gold nhưng vẫn phải có khi nộp cuối. |

### Đủ 28 tệp snapshot trong `ket-qua/snapshots/`

Mỗi hàng có 4 tệp, tổng 7 hàng = 28 tệp. Tác giả chịu trách nhiệm phần việc của mình đủ lịch sử; người thực hiện từng lượt xuất tệp ngay sau khi lưu, Lâm gom và kiểm danh sách.

| Xong | Mốc | L1 — Đức phụ trách | L2 — Lâm phụ trách | L3 — Tá phụ trách | L4 — Quang phụ trách |
| --- | --- | --- | --- | --- | --- |
| [ ] | Pre-label gốc | `r0_L1.csv` | `r0_L2.csv` | `r0_L3.csv` | `r0_L4.csv` |
| [ ] | Vòng 1 — T | `r1_L1_T.csv` | `r1_L2_T.csv` | `r1_L3_T.csv` | `r1_L4_T.csv` |
| [ ] | Vòng 1 — K1 | `r1_L1_K1.csv` | `r1_L2_K1.csv` | `r1_L3_K1.csv` | `r1_L4_K1.csv` |
| [ ] | Vòng 1 — K2 | `r1_L1_K2.csv` | `r1_L2_K2.csv` | `r1_L3_K2.csv` | `r1_L4_K2.csv` |
| [ ] | Vòng 2 — T | `r2_L1_T.csv` | `r2_L2_T.csv` | `r2_L3_T.csv` | `r2_L4_T.csv` |
| [ ] | Vòng 2 — K1 | `r2_L1_K1.csv` | `r2_L2_K1.csv` | `r2_L3_K1.csv` | `r2_L4_K1.csv` |
| [ ] | Vòng 2 — K2 | `r2_L1_K2.csv` | `r2_L2_K2.csv` | `r2_L3_K2.csv` | `r2_L4_K2.csv` |

**Bản nhãn v0:** 4 tệp `r1_L<n>_K2.csv`. **Bản nhãn v1:** 4 tệp `r2_L<n>_K2.csv`. Khóa tên tệp và mốc commit v1 trước QC5; Coach so Gold trên đúng bộ này.

### Tệp kết quả đánh giá cần giữ kèm để đối chiếu

Tá bàn giao `ket-qua/flags_eval_r1.csv`, `ket-qua/script_eval_r1.json`, `ket-qua/flags_eval_r2.csv`, `ket-qua/script_eval_r2.json`; Lâm giữ kết quả `audit_report` nếu đã xuất. Đây là đầu ra lệnh trong lab để chứng minh số liệu của báo cáo; không thay thế `script_report.md` hay các tệp bắt buộc ở trên.

### Soát trước khi nộp

- [ ] Hồ sơ hai vòng, QC và cuối buổi đủ như bảng trên; slide có thể làm sau nhưng không được thiếu trong hồ sơ cuối.
- [ ] Lâm đã chép `TEAM.md` vào `ket-qua/TEAM.md`, đối chiếu vai với hai lịch; Tuyền xác nhận đúng bộ v1 dùng cho QC.
- [ ] Chạy các checkpoint từ gốc repo, đọc và xử lý thông báo thiếu hồ sơ. Công cụ chỉ kiểm hình thức, không xác nhận nhãn đúng:

```sh
python -m labkit --checkpoint round-1
python -m labkit --checkpoint qc
python -m labkit --checkpoint submit
```

- [ ] Không đưa BIN/PCD, ảnh camera, ảnh BEV hay Gold của Coach vào fork. PDF công khai dùng bảng, biểu đồ và sơ đồ.
- [ ] Soát đúng danh sách hồ sơ trước commit, commit/push lên fork Public; mỗi người nộp URL trang chính của cùng fork trên LMS theo hạn lớp. Nếu lớp không có hạn riêng, theo `SUBMISSION.md`: 23:59 giờ Việt Nam trong ngày lab.
- [ ] Mỗi người làm exit ticket riêng do Coach phát/thu. `ngay-24/phieu-ca-nhan.md` là bài tự luyện bằng ảnh riêng, không thay thế hồ sơ nhóm nếu Coach chưa thông báo.

## Tạo lịch khi đã nhận đủ frame

Lưu đúng 24 mã ở bảng phân chia vào `local/frames.txt`, mỗi dòng một mã: `s01f00` đến `s01f05`, tiếp theo `s02f00` đến `s02f05`, `s03f00` đến `s03f05`, cuối cùng `s04f00` đến `s04f05`. Khi làm từ repo Day 14, mỗi người dùng file `frames_L1.txt`, `frames_L2.txt`, `frames_L3.txt` hoặc `frames_L4.txt` chỉ chứa đúng 6 mã của mình cho cả tạo task và chạy pre-label. Chạy từ gốc repo Day 24:

```sh
python scripts/session.py local/frames.txt "Nguyễn Cao Ngọc Đức" "Trần Thọ Lâm" "Lê Trung Tá" "Nguyễn Thanh Quang" --out ket-qua/schedule.csv
python scripts/session.py local/frames.txt "Nguyễn Cao Ngọc Đức" "Trần Thọ Lâm" "Lê Trung Tá" "Nguyễn Thanh Quang" --round 2 --out ket-qua/schedule_r2.csv
```

Mỗi người ghi một việc đã làm và một thay đổi sẽ thử ở vòng 2. Đưa phần tự đánh giá và số liệu vào báo cáo riêng của nhóm.
