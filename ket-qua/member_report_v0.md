# Báo cáo sau vòng 1

Nguyễn Thanh Quang phụ trách tổng hợp

Sau vòng 1, phần thay đổi dễ thấy nhất nằm ở việc nhận diện đúng loại đối tượng và đặt hộp sát với vật thực tế. Một số hộp ban đầu bị gán nhầm lớp; một số khác có đáy thấp hơn mặt đường hoặc chiều cao vượt mái xe. Các trường hợp đã xác nhận được ghi lại trong nhật ký, còn những chỗ chưa rõ được giữ để kiểm tra tiếp.

Bảng dưới ghi số hộp qua từng lượt. r0 là bản ban đầu, T là bản tác giả, K1 và K2 là hai lượt kiểm theo lịch. Số hộp giảm hay tăng chỉ cho biết nhãn đã thay đổi ra sao, chưa nói lên chất lượng tốt hơn bao nhiêu.

| Phần việc | Ban đầu | Sau tác giả | Sau K1 | Sau K2 |
| --- | ---: | ---: | ---: | ---: |
| L1 — Nguyễn Cao Ngọc Đức | 173 | 123 | 121 | 121 |
| L2 — Trần Thọ Lâm | 27 | 27 | 27 | 27 |
| L3 — Lê Trung Tá | 37 | 43 | 43 | 43 |
| L4 — Nguyễn Thanh Quang | 151 | 138 | 130 | 130 |

Ở phần L1 của Nguyễn Cao Ngọc Đức, bốn hộp đang ghi là Car thực tế bao người đi xe hai bánh. Lớp đã được đổi sang Cyclist, nhưng kích thước và hướng của các hộp này vẫn cần đo lại. Bài học ở đây là cần xem cả người và xe trước khi chọn lớp, rồi kiểm tra lại hình dạng hộp sau khi đổi nhãn.

Phần L2 của Trần Thọ Lâm có tám lỗi được ghi vào nhật ký: bốn lỗi đáy, hai lỗi kích thước và hai lỗi nhầm lớp. Những sửa đổi đáng chú ý là hạ một hộp đang nổi, sửa lại hai lớp Car/Bus bị đảo và chỉnh đáy của ba hộp xe buýt. Hai hộp xe buýt cũng được sửa chiều cao. Bản r0 từng bị xóa đã được khôi phục từ lịch sử Git để giữ đủ căn cứ so sánh.

Với phần L3 của Lê Trung Tá, script còn đánh dấu 18 trường hợp cần xem lại kích thước. Các trường hợp này chưa được chốt là lỗi vì LiDAR có chỗ chỉ nhìn thấy một mặt của xe. Phần script hiện phát hiện được sáu trong 21 lỗi đã ghi nhận của cả nhóm. Kết quả cho thấy công cụ hữu ích để chọn chỗ cần xem trước, nhưng vẫn bỏ sót các lỗi như nhầm lớp và hộp bám vào xe thu dữ liệu.

Phần L4 của Nguyễn Thanh Quang có chín lỗi được ghi nhận, gồm bảy hộp không có vật thật, một lỗi che khuất và một lỗi nhầm lớp. Trường hợp ở s04f03, hộp số 86, đã được đổi từ Cyclist sang Pedestrian sau khi xem rõ người đi bộ mang vật trên vai. Hai hộp số 95 và 96 trong cùng frame vẫn cần đối chiếu thêm, chưa đủ căn cứ để xóa một hộp.

Đặng Anh Tuyền phụ trách bước QC tiếp theo. Kế hoạch là chọn 60 hộp, chia đều 15 hộp cho mỗi phần, đồng thời rà lại cả 24 frame để tìm vật có thể bị bỏ sót. Danh sách frame bẫy vẫn cần Coach xác nhận.

Như vậy, nhật ký vòng 1 có tổng cộng 21 lỗi đã xác nhận. Sang vòng 2, việc cần ưu tiên là kiểm lại các sửa đổi này và làm rõ những trường hợp còn nghi ngờ. Nhóm chưa có mục tiêu bằng số được từng thành viên xác nhận trước vòng 2, nên báo cáo chưa dùng các kết quả trên để tính điểm cải thiện cá nhân.

Tên thành viên được giữ theo phân công. Các lượt bổ sung trong đợt cập nhật ngày 11-12-2026 có trợ lý hỗ trợ sửa trực tiếp trên file theo yêu cầu của Tuyền; chưa có xác nhận từng thành viên đã tự kiểm độc lập.

Số liệu đối chiếu nằm trong `audit_log_r1.csv`, các snapshot vòng 1 và `script_eval_r1.json`.
