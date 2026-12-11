# Báo cáo sau vòng 2

Nguyễn Thanh Quang phụ trách tổng hợp

Đến lần cập nhật này, hồ sơ đã lưu đủ 28 snapshot theo các mốc của hai vòng. Bộ cuối có 321 hộp trên 24 frame: L1 có 121 hộp, L2 có 27 hộp, L3 có 43 hộp và L4 có 130 hộp. Số hộp không đổi so với cuối vòng 1; vòng 2 chủ yếu kiểm lại dữ liệu và ghi rõ những trường hợp còn phải xem tiếp.

Nguyễn Cao Ngọc Đức phụ trách L1 và guideline chung. Bốn trường hợp Car nhầm thành đối tượng đi xe hai bánh đã được đổi sang Cyclist ở vòng 1. Sang vòng 2, phần cần tiếp tục xử lý là kích thước và hướng của các hộp này. Guideline v1 cũng đã bổ sung bước nhìn camera phía trước và hai bên để nhận ra hộp bám vào chính xe thu dữ liệu. Đề xuất CR-DUC-01 được Tuyền duyệt trước khi áp dụng.

Ở phần L2 của Trần Thọ Lâm, các sửa đổi về đáy và chiều cao xe buýt được giữ lại để kiểm tra. Vòng 2 có thêm một thay đổi ở s02f00, hộp số 9419: bật thuộc tính occluded vì phần dưới xe bị cây và dải phân cách che. Hình học của hộp này chưa được dời theo mặt phẳng đường ước lượng, do khu vực xung quanh có thể làm sai kết quả tính. Hồ sơ lịch, snapshot và mã băm cũng đã được gom để tránh nhầm phiên bản.

Lê Trung Tá phụ trách script kiểm lỗi. Công cụ hiện có sáu luật và đã chạy trên đủ bốn phần việc ở cả hai vòng. Ở vòng 1, script bắt được sáu trong 21 lỗi đã xác nhận, tương ứng recall khoảng 28,57%. Trong 250 cảnh báo, có sáu cảnh báo khớp nhật ký, nên precision tối thiểu theo nhật ký là 2,40%. Vòng 2 sinh 198 cảnh báo trên các bản T/K1, nhưng nhật ký chưa chốt lỗi mới nên chưa tính được recall. Những cảnh báo chưa khớp vẫn cần xem lại, chưa thể gọi là cảnh báo sai.

Với phần L4 của Nguyễn Thanh Quang, bản cuối giữ 130 hộp. Trường hợp số 86 ở s04f03 đã được sửa thành Pedestrian trong vòng 1. Các câu hỏi về hình học, che khuất và hai hộp số 95/96 vẫn còn mở. Báo cáo Gold được chuẩn bị riêng, đang chờ số Coach công bố theo xác nhận của Tuyền.

Đặng Anh Tuyền phụ trách QC. Hồ sơ hiện có danh sách 60 hộp mẫu và ghi nhận sàng lọc trên 24 frame. Lần QC tiếp theo đã đối chiếu đủ 60 panel BEV/Side với ảnh camera: chốt 7 hộp đúng, 3 hộp sai và giữ 50 hộp chưa đủ căn cứ. E1 nặng ở L1 s01f04 #304 và E5 nặng ở L2 s02f04 đã được ghi nhận. Theo yêu cầu của Tuyền, hồ sơ hiện để Hold để xử lý và kiểm lại, chưa xác nhận đạt nghiệm thu. Báo cáo chưa ký xác nhận đạt.

Chưa có đủ cơ sở để nói chất lượng đã tăng bao nhiêu sau hai vòng. Số cảnh báo giảm từ 250 xuống 198 không thể dùng trực tiếp làm tỷ lệ cải thiện, vì chúng được tạo trên các bản nhãn ở những giai đoạn khác nhau. Nhóm cũng chưa có đủ mục tiêu cá nhân được xác nhận và hai lần đo chất lượng tương ứng để tính mức đạt mục tiêu theo rubric.

Các lượt bổ sung được trợ lý hỗ trợ trực tiếp trên file theo yêu cầu của Tuyền; tên người phụ trách vẫn giữ theo lịch. Một số bản không thay đổi sau lượt kiểm và được lưu lại để truy phiên bản. Những bản lưu này chưa thay cho xác nhận kiểm chéo độc lập của từng thành viên.

Phần slide đã bỏ theo yêu cầu của Tuyền. Hồ sơ đủ cấu trúc để bàn giao trạng thái hiện tại, còn nghiệm thu chất lượng và đối chiếu Gold chưa hoàn tất. Có thể xem chi tiết trong `decision.md`, `final_manifest.csv` và các tệp đánh giá script của hai vòng.
