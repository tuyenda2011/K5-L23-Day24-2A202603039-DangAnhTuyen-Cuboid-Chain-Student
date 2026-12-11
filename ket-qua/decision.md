# Kết quả kiểm tra QC5

Đặng Anh Tuyền phụ trách

**Trạng thái hiện tại: Hold — tạm giữ bộ nhãn để xử lý và kiểm lại.** Đặng Anh Tuyền yêu cầu chuyển trạng thái hồ sơ sang Hold. Các phát hiện QC bên dưới được giữ nguyên; trạng thái này chưa xác nhận bộ nhãn đạt nghiệm thu.

Bộ nhãn đang kiểm có 321 hộp trên 24 frame, giữ nguyên bốn tệp và mã băm trong `final_manifest.csv`. Không sửa đè nhãn trong lúc kiểm để giữ đúng phiên bản làm căn cứ.

## Những lỗi đã xác minh

Trong mẫu 60 hộp, QC007 ở L1, frame s01f04, hộp 304 bị ngược đầu. Trên cam06, đầu ô tô bạc nằm bên trái ảnh nhưng hướng +X đang lưu lại chiếu vào đuôi xe bên phải. Phép chiếu đầu/đuôi bằng calibration và BEV cho thấy hướng bị đảo xấp xỉ 180°, thuộc E1 nặng theo R-HUONG-01.

QC011, cùng frame L1, hộp 312 đang mang lớp Car trong khi camera cho thấy xe tải thùng chở hàng HSL. Phép chiếu tâm hộp trùng cabin xe tải. Đây là E4 chính theo R-LOP-01. QC055 ở L4, frame s04f02, hộp 53 có đáy cao hơn đường local khoảng 0,37 m; Side và camera của minivan cùng xác nhận phần gầm/bánh nằm thấp hơn hộp. Đây là E2 chính, vượt ngưỡng 0,30 m.

Khi quét frame còn phát hiện một người đang đạp xe ở L2, s02f04, chưa có hộp nhãn. Ảnh cam03 cùng timestamp 1616618397499 và phép chiếu LiDAR cho 71 điểm tiền cảnh khớp người/xe, nằm trong dải khoảng 23,58–25,11 m. Tâm cụm điểm cách LiDAR khoảng 24,1 m; hộp hiện có gần nhất cách tâm cụm hơn 11 m. Đây là E5 nặng vì vật rõ trên ảnh, có điểm LiDAR và nằm trong 30 m. Phát hiện được ghi riêng trong `qc5-frames.csv`, không gán một box ID giả.

## Phạm vi kiểm và cách tính

Đã đối chiếu 60 hộp mẫu với các hình BEV/Side và bộ ảnh camera cùng frame. Chốt được 7 hộp đúng trong phạm vi quan sát và 3 hộp sai (1 nặng, 2 chính); 50 hộp còn thiếu căn cứ để chốt hết biên/hướng hoặc phần bị che, được ghi lý do riêng trong `qc5.csv`. Không coi các hộp này là đúng. Hai lỗi chính tương ứng 2/60 hộp được chọn, nhưng chưa được dùng làm tỷ lệ lỗi chính cuối cùng vì còn 50 hộp chưa chốt.

Danh sách mẫu vẫn giữ 15 hộp mỗi phần, có hai Bus và 12 hộp ở dải trên 30 m; chưa có frame bẫy do Coach xác nhận. Đã sàng lọc 24 frame và xác minh E5 trên một frame. Các lượt quét còn mở vẫn được giữ trong nhật ký, không ghi frame sạch khi chưa có căn cứ.

Hồ sơ hiện để Hold theo yêu cầu của Tuyền. Khi đối chiếu tự động với quy tắc gốc trong `docs/qc5.html`, các lỗi nặng đã xác minh vẫn cho kết quả Rework. Hai thông tin này được ghi riêng: Hold là trạng thái quản lý hiện tại, còn các lỗi vẫn phải sửa trước khi nghiệm thu.

## Việc cần sửa và kiểm lại

Phần L1 do Nguyễn Cao Ngọc Đức phụ trách cần sửa hướng hộp 304, đổi lớp và đo lại hộp 312. Phần L2 do Trần Thọ Lâm phụ trách cần bổ sung Cyclist ở s02f04 và rà các frame lân cận để tránh bỏ sót cùng đối tượng. Phần L4 do Nguyễn Thanh Quang phụ trách cần đặt lại đáy hộp 53 theo đường tại vị trí vật. Tá tiếp tục hỗ trợ script, còn các hộp chưa chốt được giữ trong danh sách kiểm lại.

Sau sửa, Lâm lập phiên bản/mã băm mới; Tuyền kiểm lại các lỗi đã nêu cùng phần bị ảnh hưởng trước khi ra quyết định mới. Kết quả QC hiện tại không phải Release và chưa được dùng để nhận điểm Gold.

Người phụ trách: Đặng Anh Tuyền. Trợ lý hỗ trợ kiểm ngoại tuyến theo yêu cầu của Tuyền; chưa ghi chữ ký thay bạn. Ngày cập nhật: 11-12-2026, giờ Việt Nam. Ảnh và điểm LiDAR minh chứng giữ local; các phép đo, ID và đường dẫn nguồn nằm trong hai nhật ký QC.
