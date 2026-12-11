# Phiên làm việc nhóm — Day 24

## Cập nhật ngoại tuyến 11-12-2026

Theo yêu cầu của Đặng Anh Tuyền, trợ lý tiếp tục sửa trực tiếp trên CSV, không mở CVAT. Giữ họ tên theo phân công trong `TEAM.md`, `schedule.csv`, `schedule_r2.csv`; tên vai không thay thế chữ ký hoặc xác nhận tham gia thực tế của từng người.

- Nhánh bắt đầu: `main`, commit `eac8c7b`, đã gom các nhánh của nhóm.
- Dữ liệu thực tế: `Data-VF/sequence_01` đến `sequence_04`, sáu frame đầu của mỗi sequence; ảnh bảy camera và BIN giữ local.
- Lâm: khôi phục r0 L2 nguyên byte từ Git, gom audit và lập `snapshot_inventory.csv` gồm mã băm từng tệp hiện có.
- Các lượt vòng 1/vòng 2 ngoại tuyến đã lưu; audit vòng 1 21 dòng, audit vòng 2 chưa có lỗi mới được chốt. Script đã đánh giá toàn lịch hai vòng; xem `offline_round1_passes.csv`, `offline_round2_passes.csv` và `script_report.md`.
- Chưa mở/kết nối hoặc đồng bộ task CVAT trong phiên này. Không tự điền task/job của các máy khác.
- Đã khóa bốn CSV K2 vòng 2 với SHA256 tại `final_manifest.csv`, tổng 321 hộp/24 frame. QC đã đối chiếu 60 mẫu (7 đúng, 3 sai, 50 chưa chốt) và sàng lọc 24 frame; E1 nặng L1 #304 và E5 nặng L2 s02f04 đã xác minh; theo yêu cầu Tuyền, trạng thái hiện tại là Hold để xử lý và kiểm lại, chưa ký. Chưa có số Gold từ Coach theo xác nhận của Tuyền.
- Tuyền yêu cầu bỏ present.pdf. Kiểm cấu trúc gói bằng `python -X utf8 -m labkit --checkpoint submit --skip-presentation`; các yêu cầu khác giữ nguyên.
- Các checkpoint ngoại tuyến không giả định kiểm chéo độc lập của hai thành viên. Phương pháp và người phụ trách theo lịch ở offline_round1_passes.csv/offline_round2_passes.csv.

## Ghi nhận L3 trước đó — Lê Trung Tá

- Phạm vi: 6 frame `s03f00` đến `s03f05`, theo đúng [TEAM.md](../TEAM.md).
- Nhiệm vụ: tác giả L3 và phát triển script kiểm lỗi trong `ket-qua/checks.py`.
- Mã băm danh sách 24 frame: `cc17754066f2dbd8f45dd206f85b5957edee2b8958f1b1be45f1a188fe4052f1`.
- Snapshot gốc L3: `ket-qua/snapshots/r0_L3.csv`.
- Snapshot tác giả vòng 1 hiện có: `ket-qua/snapshots/r1_L3_T.csv`.
- Task/job CVAT thực tế, mã tài nguyên pre-label và thời điểm phiên làm việc: chưa ghi nhận trong workspace; không tự điền ID giả.
- Các snapshot hoặc audit lượt kiểm chưa có trong workspace sẽ phải do người thực hiện lượt tương ứng xuất và bàn giao; không thay bằng dữ liệu giả.
