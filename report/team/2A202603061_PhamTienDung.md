# Báo cáo cá nhân Day 25 · Phạm Tiến Dũng

**MSSV** `2A202603061` · **Lớp** K5-L2 · **Nhóm** 024 · **Vai trò** P2

Tôi phụ trách script: `src/batch_checks.py` (quy tắc đo cả lô), `scripts/fix_lot.py` (thêm chế độ `--dry-run`) và các tệp sửa `lo1_fixed.json`, `lo4_fixed.json`, `lo6_fixed.json`. Tôi mở 17 box trong ngân sách 40 lượt của nhóm: lo1 5, lo2 1, lo3 2, lo4 3, lo6 6.

## Phiếu cá nhân

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | Không có dòng T1 mang mã P2 trong nhật ký. | Phần T1 do bạn khác ghi trong `prelabel_report.md`. | Không có. |
| Lô của tôi ở vòng 1 (lo3) | Script không cờ cả lô. Hai box rỗng là E6, lỗi lẻ. | `s01f33:p24` và `s05f24:p15`: ảnh camera không có ô tô ở vị trí box, dải điểm thẳng là hàng rào và xe đạp. Nhật ký ghi E6, mức `chinh` (đề xuất). | Mức lỗi chờ P1 chốt. Chưa kiểm E4, E5, E8 toàn frame. |
| Lô của tôi ở vòng 2 (lo1, lo2) | lo1 có lỗi cả lô L-XY. lo2 không có cờ. | lo1: ba box `s01f59:p21`, `s01f29:p33`, `s01f59:p39` lệch cùng hướng khoảng 0,57 m. Dò dịch tối ưu cho (−0,50; +0,35) m, còn lo3 và lo5 gần (−0,05; 0). lo2: `s01f44:p23` là Cyclist đúng hướng, chỉ lệch nhẹ. | Sửa lo1 bằng `--dx -0.45 --dy 0.37`. Kiểm yaw lo2 mới trên một box, chưa đủ để nói cả lô đúng yaw. |
| Lô của tôi ở vòng 3 (lo6) | Phép sửa đạt. | Ba box `s05f41:p7`, `s04f47:p8`, `s05f41:p1` có đáy cách mặt đất 0,11 m, 0,16 m và −0,13 m. | Trung vị toàn lô 0,535 m xuống 0,105 m. Cần xác minh các lần xóa ở QC. |
| Một cảnh báo của script mà tôi cho là nhầm | `batch_rule_base` mẫu so trung vị đáy từng class với `REF_BASE`. | Nó cờ L-Z cho lo1, lo3, lo4 và lo6 vì Cyclist và Pedestrian ít box. Chỉ lo6 là L-Z thật. | Đã thay bằng so với mặt đất đo tại chỗ (`ctx.ground_z`), ngưỡng 0,30 m. |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | Chưa có trường hợp đúng như mô tả. | Gần nhất là `s01f59:p39` (Cyclist lo1): ban đầu bị ghi nhầm là sai yaw `nang`. Xoay thử không khớp hơn, nên đã đính chính thành E7. | Không có. |

Chưa đối chiếu với đáp án của Coach ở T7 tại thời điểm viết.

**Một điều tôi đổi sau khi mở box:** phép sửa lo1. Số đo script ban đầu cho 0,213 m (tâm điểm LiDAR trừ tâm box), nên tôi sửa `--dx -0.15 --dy 0.15`. Khi mở box trong CVAT, độ lệch trông lớn hơn nhiều (khoảng 0,57 m). Dò dịch tối ưu cho (−0,50; +0,35) m, tức số đo cũ thiếu vì LiDAR chỉ thấy một mặt xe. Tôi đổi sang `--dx -0.45 --dy 0.37`, độ lệch còn lại (0,00; −0,05) m.

## Exit ticket

1. Lỗi cả lô lặp lại cùng hướng và cùng độ lớn trên nhiều box của một lô, còn lỗi một box thì không. Ví dụ L-Z ở lo6: trên 178 box có đo được mặt đất, trung vị đáy box cao hơn mặt đất 0,535 m và 76% lệch quá 0,30 m, trong khi các lô khác khoảng 0,05–0,11 m. Ba box mở trước sửa lệch 0,53 m, 0,61 m và 0,71 m.
2. Tôi giữ phép hạ lo6 0,43 m vì trung vị giảm từ 0,535 m xuống 0,105 m. Tôi xác minh trên ba box khác với các box đã dùng để xác nhận lỗi (`s05f41:p7`, `s04f47:p8`, `s05f41:p1`): đáy cách mặt đất 0,11 m, 0,16 m và −0,13 m, trong ngưỡng ±0,30 m. Nếu chỉ số xấu đi hoặc lệch ngược có hệ thống thì tôi hoàn tác bằng cách chạy lại `fix_lot.py` từ `prelabel.json` gốc.
3. Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm xem hết cả 7, chọn Hold và ghi `qc_shortfall` trong `ket-qua/diagnosis.json`, ví dụ "Còn 7 box trong bán kính 50 m sau sửa". Giữ Hold đến lúc nộp.
