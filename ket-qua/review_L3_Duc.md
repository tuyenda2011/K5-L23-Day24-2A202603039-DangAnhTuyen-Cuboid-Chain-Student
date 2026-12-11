# Kết quả rà sơ bộ L3 của Đức

Đầu vào là snapshot tác giả `ket-qua/snapshots/r1_L3_T.csv` trên `main` tại commit `d1e882a`. Snapshot có 43 hộp trên sáu frame `s03f00`–`s03f05`. Đã dựng ảnh đối chiếu camera và LiDAR cho cả sáu frame để rà các ca ưu tiên. Đây là ghi chú phục vụ Quang kiểm K1 và Đức kiểm lại ở K2.

| Frame và ID | Kết quả đối chiếu | Xử lý tiếp |
| --- | --- | --- |
| `s03f00 #10836` | Hộp của sedan tối màu rộng 2,34 m, vượt khoảng 1,70–1,90 m của sedan theo Bảng 4.3. Trên cam09, biên hộp vượt thân xe. | E3 về chiều rộng. Đối chiếu mặt cắt LiDAR để chốt chiều rộng và giữ đúng tâm. |
| `s03f00 #10835`, `s03f01 #10842`, `s03f02 #10855`, `s03f03 #10862`, `s03f04 #10870`, `s03f05 #10877` | Cụm hộp `Car` chiếu vào van trắng trên cam09, rộng 2,54–2,56 m. Góc này thấy đầu xe, còn thiếu bằng chứng để phân loại công năng. | Kiểm góc bên để chốt van chở người hay chở hàng theo `R-LOP-01` trước khi sửa lớp hoặc kích thước. |

Script nhóm báo 18 cờ kích thước trên bản tác giả. Các cờ dùng để chọn hộp cần coi lại. Các đề xuất ở trên chưa ghi vào CVAT hay audit chính thức. Mốc vào K2 là snapshot `r1_L3_K1.csv` sau khi Quang lưu lượt K1.
