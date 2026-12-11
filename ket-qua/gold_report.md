# Báo cáo đối chiếu Gold

Nguyễn Thanh Quang phụ trách

Theo xác nhận của Đặng Anh Tuyền, nhóm hiện chưa có kết quả Gold do Coach công bố. Vì vậy, báo cáo này mới ghi lại bộ nhãn sẽ dùng để đối chiếu, chưa có F1 hay điểm Gold.

Bộ đang lưu gồm bốn bản K2 vòng 2, tổng cộng 321 hộp trên 24 frame. Tên tệp và mã băm nằm trong `final_manifest.csv`. Hồ sơ QC hiện để Hold theo yêu cầu Tuyền; các lỗi đã ghi nhận cần được xử lý và kiểm lại. Nếu có sửa sau lần khóa này, cần cập nhật phiên bản và kiểm lại phần liên quan trước khi dùng bộ nhãn đó để so Gold.

Khi nhận kết quả từ Coach, Quang sẽ bổ sung F1 và số hộp Gold của từng lớp Car, Truck, Bus, Pedestrian, Cyclist; số cặp ghép đúng lớp với BEV-IoU từ 0,50; số ca ngược đầu hơn 90°; sai số đáy trung bình theo mét và sai số kích thước theo phần trăm. Cũng cần ghi rõ Coach đã dùng phiên bản nhãn nào và thời điểm công bố.

F1 chung được tính theo số hộp Gold của từng lớp, đúng hướng dẫn trong `RUBRIC.md`. Phần F1 có tối đa 15 điểm: từ F1 không quá 0,50 được 0 điểm đến F1 từ 0,85 được 15 điểm, các mức ở giữa tăng tuyến tính. Phần hướng được 4, 3, 1 hoặc 0 điểm khi có lần lượt 0, 1, 2 hoặc ít nhất 3 ca ngược đầu. Điểm đáy và kích thước sẽ lấy từ kết quả Coach, không tính thay bằng số cảnh báo script.

Tài liệu được trợ lý hỗ trợ chuẩn bị theo yêu cầu của Tuyền, giữ Quang ở phần phụ trách theo phân công. Phần đối chiếu Gold vẫn đang chờ số liệu và chưa có xác nhận của Coach.
