# Báo cáo script kiểm lỗi

Lê Trung Tá phụ trách

Script được dùng để tìm những hộp nên xem lại trước, giúp việc rà nhãn bớt dàn trải. Khi công cụ đánh dấu một hộp, vẫn cần mở đúng ảnh và dữ liệu LiDAR để quyết định. Trong dữ liệu này, đường có dải phân cách, vật bị che và xe chạy ngược chiều đều có thể làm script đưa ra cảnh báo dù nhãn chưa chắc sai.

Hiện có sáu luật trong `checks.py`:

| Luật | Nội dung kiểm tra |
| --- | --- |
| R_DAY — E2 | Đánh dấu khi đáy lệch hơn 0,30 m so với mặt đường ước lượng. |
| R_SIZE — E3 | Tìm kích thước nằm ngoài khoảng tham chiếu sau khi tính dung sai 15%. |
| R_PTS — E6 | Nhắc xem lại hộp có ít điểm LiDAR trong vùng đáy hộp. |
| R_OVERLAP — E7 | Tìm các hộp có vùng đáy chồng lấn đáng kể. |
| R_YAW_CONSISTENCY — E1 | Nhắc xem lại hướng lệch hơn 90° so với vật cùng lớp ở gần. |
| R_OCCLUDED_EVIDENCE — E8 | Đánh dấu hộp có thuộc tính che khuất nhưng ít điểm LiDAR bên trong. |

Các ngưỡng được giữ theo mã hiện có. Tên R_* ở đây là tên luật script; các mã như R-HUONG-01 hay R-DAY-01 trong guideline là quy tắc dùng khi gán và kiểm nhãn. Sáu luật chưa bao quát được mọi lỗi nhầm lớp, bỏ sót vật hoặc xác định che khuất.

## Kết quả chạy trên hai vòng

Mỗi vòng, script chạy trên tám snapshot T/K1 của bốn phần việc. Lỗi do K1 tìm thấy được so với bản T; lỗi do K2 tìm thấy được so với bản K1. Cách này giữ đúng trạng thái nhãn mà người kiểm đã nhận, thay vì dùng bản K2 đã sửa để đánh giá khả năng phát hiện lỗi trước đó.

Ở vòng 1, nhật ký có 21 lỗi so được với snapshot đầu vào. Script phát hiện sáu lỗi trong số đó, nên recall là 6/21, khoảng 28,57%. Tổng cộng công cụ tạo 250 cảnh báo; sáu cảnh báo khớp nhật ký cho precision tối thiểu 6/250, tức 2,40%. Các cảnh báo còn lại chưa được phân xử hết, vì vậy chưa thể xem tất cả là cảnh báo nhầm. Không có dòng audit nào nằm ngoài snapshot đầu vào.

Ở vòng 2, script tạo 198 cảnh báo trên các bản T/K1. Nhật ký vòng này mới có tiêu đề, chưa có lỗi mới được chốt, nên recall để `null` do mẫu số bằng không. Tệp kết quả ghi tỷ lệ khớp nhật ký là 0/198; con số này không phải precision thực tế và cũng không có nghĩa cả 198 cảnh báo đều sai. Nó chỉ cho biết chưa có lỗi được xác nhận trong nhật ký để đối chiếu.

## Những trường hợp đã xem lại

Một cảnh báo có ích là hộp số 9422 ở L2. Ảnh camera và hình nhìn ngang LiDAR đều cho thấy hộp đang nổi trên xe. Đáy được hạ từ khoảng -0,98 m xuống -1,90 m. Sau sửa, số điểm nằm trong hộp tăng từ 74 lên 211. Số điểm này giúp kiểm lại tác dụng của thao tác, chưa phải số đo độ chính xác.

Hai hộp 9425 và 9428 cũng ở L2 bị đảo lớp Car/Bus. Camera cho thấy rõ loại xe, nhưng sáu luật hiện tại không có bộ nhận dạng lớp nên không bắt được hai lỗi này. Với các hộp xe buýt 9423, 9432 và 9435, ảnh và LiDAR cho thấy đáy thấp; hai hộp có chiều cao hơn 4,16 m còn vượt lên trên mái xe. Các sửa đổi được ghi trong audit. Việc đối chiếu cùng xe buýt biển 7-9693 giữa các frame giúp chọn chiều cao phù hợp hơn.

Ngược lại, hộp 9419 cho thấy giới hạn của cách ước lượng mặt đường. Xe nằm bên kia dải phân cách và bị cây che phần dưới, nên chưa đủ căn cứ để dời hộp theo mặt phẳng tính được. Vòng 2 chỉ bật thuộc tính occluded theo ảnh.

Ở L1, bốn hộp Car đã được đổi thành Cyclist nhưng hình học vẫn cần đo lại. Ở L3, 18 cảnh báo kích thước còn chờ xem xét vì một số vật chỉ có điểm trên một mặt. Ở L4, ảnh cam07 giúp sửa hộp 86 thành Pedestrian; hai hộp 95/96 vẫn được giữ để đối chiếu thêm, chưa xóa chỉ vì hình chiếu chồng nhau.

Các ví dụ tự tạo trong unit test không được tính vào kết quả đánh giá nhãn. Ảnh camera và BEV phục vụ kiểm tra được giữ trong `local/review/`, không đưa vào hồ sơ public.

## Chạy lại kết quả

```powershell
python scripts/script_eval.py ket-qua/checks.py ket-qua/audit_log_r1.csv --snapshots ket-qua/snapshots --data-vf Data-VF --round 1 --schedule ket-qua/schedule.csv --out ket-qua/script_eval_r1.json --flags-out ket-qua/flags_eval_r1.csv
python scripts/script_eval.py ket-qua/checks.py ket-qua/audit_log_r2.csv --snapshots ket-qua/snapshots --data-vf Data-VF --round 2 --schedule ket-qua/schedule_r2.csv --out ket-qua/script_eval_r2.json --flags-out ket-qua/flags_eval_r2.csv
python -X utf8 -m labkit --checkpoint submit --skip-presentation
```

Kết quả JSON làm tròn tỷ lệ đến ba chữ số thập phân; các phần trăm trong báo cáo được tính từ số đếm gốc. Tệp `_partial` của L2/L4 được giữ để tra lần chạy trước, còn kết quả toàn lịch nằm trong `script_eval_r1.json` và `script_eval_r2.json`.

Các lượt chạy mới có trợ lý hỗ trợ theo yêu cầu của Tuyền. Cổng QC từng lượt được ghi trong `offline_round2_passes.csv`; các ca chưa rõ vẫn chờ phân xử. QC sau K2 đã xác minh lỗi nặng; hồ sơ hiện để Hold theo yêu cầu Tuyền để xử lý và kiểm lại, chi tiết trong decision.md. Các lỗi QC này không được đưa ngược vào audit K1/K2 để làm thay đổi phép đo script của các lượt trước đó.
