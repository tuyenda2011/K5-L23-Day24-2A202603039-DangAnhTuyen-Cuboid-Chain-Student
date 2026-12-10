# Script kiểm lỗi — Lê Trung Tá

## Luật hiện có

| Luật | Mã lỗi | Mục đích |
| --- | --- | --- |
| R_DAY | E2 | So đáy hộp với mặt đường ước lượng từ điểm lân cận |
| R_SIZE | E3 | Kiểm kích thước trong khoảng tham chiếu có dung sai 15% |
| R_PTS | E6 | Đánh dấu hộp có ít điểm LiDAR trong footprint |
| R_OVERLAP | E7 | Bắt hai hộp có footprint giao đáng kể |
| R_YAW_CONSISTENCY | E1 | Bắt hộp có hướng yaw lệch trên 90° so với vật cùng lớp gần đó |
| R_OCCLUDED_EVIDENCE | E8 | Bắt hộp che có ít điểm LiDAR trong hộp |

`ket-qua/checks.py` đã vượt yêu cầu tối thiểu 6 luật `rule_*`.

## Trạng thái đánh giá

Chưa có snapshot vòng 1/vòng 2, nhật ký audit và phiên chạy CVAT thực tế trong workspace, nên chưa thể ghi precision/recall hoặc kết quả cổng QC bằng số liệu thật. Không tự tạo số đo giả.

### Đối chiếu đã chạy trên phần L3

Trên snapshot tác giả vòng 1 `ket-qua/snapshots/r1_L3_T.csv`, script đã chạy thành công trên dữ liệu VF:

- 43 cuboid được quét.
- 18 cờ được tạo.
- Cả 18 cờ đều mang mã `E3` theo `R_SIZE`.
- Danh sách cờ đã lưu tại `ket-qua/flags_r1_L3_T.csv`.

Kết quả này mới là số cờ script sinh ra, không phải recall/precision vì chưa có audit `r1` của người kiểm và chưa có snapshot `r1_L3_K1.csv`.

Sau khi `Lâm` bàn giao hai snapshot và nhật ký:

```powershell
python scripts/script_eval.py ket-qua/checks.py ket-qua/audit_log_r1.csv --snapshots ket-qua/snapshots --data-vf Data-VF/Data-VF --round 1 --schedule ket-qua/schedule.csv --out ket-qua/script_eval_r1.json --flags-out ket-qua/flags_eval_r1.csv

python scripts/script_eval.py ket-qua/checks.py ket-qua/audit_log_r2.csv --snapshots ket-qua/snapshots --data-vf Data-VF/Data-VF --round 2 --schedule ket-qua/schedule_r2.csv --out ket-qua/script_eval_r2.json --flags-out ket-qua/flags_eval_r2.csv
```

Kết quả cần ghi cùng tử số, mẫu số, phân tích cờ chưa khớp bằng BEV và xác nhận cờ tự tạo được tách khỏi mẫu thật.
