# Ghi chú script · Nhóm T024

1. Quy tắc đo cả batch bắt được gì, với ngưỡng nào:
   - `batch_rule_base` (L-Z): trung vị (đáy box − mặt đất đo tại chỗ bằng `ctx.ground_z`), cờ khi |trung vị| > 0,30 m. Lô sạch 0,05–0,11 m; lo6 = 0,535 m (n=178, 76% box lệch > 0,3 m).
   - `batch_rule_size` (L-SIZE): trung vị dài/rộng/cao của Car so với Car điển hình 4,42 × 1,80 × 1,55 m, cờ khi ≥ 2 trục lệch > 12%. lo4 = 0,80 / 0,83 / 0,82 (n=135), 0% Car nằm trong Bảng 4.3. Lô sạch 0,91–1,00.
   - `batch_rule_xy` (L-XY): trung vị (tâm điểm LiDAR trong box − tâm box) trên box có ≥ 30 điểm, cờ khi độ lớn > 0,15 m. lo1 = (−0,150; +0,151) = 0,213 m (n=144). Lô sạch 0,00–0,09 m. Số này THẤP hơn thực tế: dò dịch box ôm nhiều điểm nhất cho (−0,50; +0,35) m, khớp 0,57 m mở box thấy; sửa dùng dx -0,45 dy +0,37.
   - `batch_rule_yaw` (L-YAW): tỉ lệ box ngược hướng > 135° so với box cùng class gần nhất trong 8 m, cờ khi > 0,5. Không lô nào bị cờ (0,15–0,32).
   - Kết quả: lo1 L-XY, lo4 L-SIZE, lo6 L-Z; lo2, lo3, lo5 không cờ.
2. Cảnh báo nhầm đã thấy (batch nào, vì sao):
   - Quy tắc mẫu so trung vị đáy box từng class với `REF_BASE` làm lo1, lo3, lo4 báo L-Z oan (Cyclist/Pedestrian ít box, lệch theo class). Đã thay bằng so với mặt đất đo tại chỗ: chỉ còn lo6.
   - Tỉ lệ ngược hướng 0,15–0,32 ở mọi lô do xe chạy ngược chiều, nên không dùng ngưỡng thấp.
3. Thứ script không bắt được và cách nhóm bù bằng cách mở box:
   - Lỗi yaw cả lô (ngược 180°) không phân biệt được với xe ngược chiều: mở box xem ảnh camera đầu xe, ít nhất 2 box/lô nghi ngờ (lo2, lo3, lo5).
   - L-XY dựa trên điểm LiDAR chỉ phủ mặt hướng cảm biến nên số đo là xấp xỉ, hướng và độ lớn phép dịch cần xác nhận bằng cách mở 2–3 box của lo1 rồi đo lại sau khi sửa.
   - Box ma (E6), box thiếu (E5), sai class (E4), occluded (E8) là lỗi lẻ, ghi vào phiếu lỗi, không kết luận cả lô.
