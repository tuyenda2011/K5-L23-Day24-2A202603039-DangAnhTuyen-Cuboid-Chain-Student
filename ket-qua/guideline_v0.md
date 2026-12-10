# Guideline gán cuboid 3D Day 24

## Phạm vi và nhãn

Dữ liệu VF gồm LiDAR và ảnh camera cùng frame. Trên CVAT, dùng một cuboid **Shape** cho mỗi vật đủ điều kiện trong bán kính ngang **50 m**. Dùng 5 nhãn `Car`, `Truck`, `Bus`, `Pedestrian`, `Cyclist`.

## Quy tắc gán và kiểm

| Rule ID | Cách làm | Mã lỗi |
| --- | --- | --- |
| [R-LOP-01] | Van chở người là `Car`. Bán tải và van chở hàng là `Truck`. Người dắt xe là `Pedestrian`. Người đang lái xe hai bánh là `Cyclist`, bao cả người và xe. | E4 chính. Nhầm `Pedestrian` ↔ `Cyclist` là nặng. |
| [R-CHE-01] | Bật `occluded` khi vật bị che một phần. Hộp bao cả phần bị che có thể suy ra. | E8 nhẹ. |
| [R-DIEM-01] | Điểm thưa vẫn gán nếu nhận ra khoảng 15–20% thể tích hoặc camera cho đủ căn cứ dựng hộp. Thiếu căn cứ thì ghi `LOW_VISIBILITY`. | E6 chính nếu xác minh hộp không có vật thật. |
| [R-HUONG-01] | Căn trục `+X` theo hướng di chuyển hoặc về đầu xe khi xe đứng yên. Với người đứng yên, căn theo hướng mặt. Kiểm bằng camera. | E1 chính khi lệch >30° đến 90°, nặng khi >90°. |
| [R-DAY-01] | Dùng Side/Front để đặt đáy `z − h/2` sát mặt đường tại vị trí vật. | E2 chính khi chênh >0,30 m. |
| [R-HINH-01] | Trên Top, Side và Front, căn tâm và kích thước theo biên vật. Đối chiếu Bảng 4.3 của Day 13. | E3 chính khi một chiều sai >15% hoặc ngoài khoảng tham chiếu. E7 chính khi tâm lệch rõ, thường >0,30 m. |
| [R-PHAMVI-01] | Quét lại cả frame đến 50 m để tìm vật đủ điều kiện còn thiếu hộp. | E5 nặng ở ≤30 m, chính ở >30–50 m. |

## Trước khi lưu

- Kiểm đủ vật, đúng lớp và `occluded`. Đối chiếu hướng, tâm, đáy và kích thước trên các góc nhìn.
- Với ca chưa rõ, ghi mã frame, ID hộp nếu có, view/camera và bằng chứng để người kiểm phân xử. Chỉ đổi quy tắc khi đề xuất đã được duyệt.
