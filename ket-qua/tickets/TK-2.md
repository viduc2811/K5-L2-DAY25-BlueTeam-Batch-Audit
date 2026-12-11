# TK-2 · Lệch XY trên lo1, đã sửa và kiểm lại

- **Mã:** TK-2
- **Batch:** lo1
- **Mức:** chinh
- **Trạng thái:** đã áp dụng phép sửa; chờ QC T6 và P1/P4 quyết định
- **Kiểu:** L-XY, biểu hiện E7
- **Hiện tượng:** P2 xác nhận box lệch khoảng 0.57 m trên nhiều box; script trước sửa có norm median offset=0.213 m (144 box đủ ≥30 điểm). Sau dx=-0.45 m, dy=+0.37 m: norm median=0.042 m (176 box đủ điểm), hết cờ L-XY.
- **Bằng chứng:** batch_report.json; batch_report_sau_sua.json; fix_log dòng lo1; audit_log dòng dữ liệu 1–3,13–14 của P2 và 22–23 của P3. P3 chạy lại rule và mở đúng bản cuối trong task/job45.
- **Ví dụ:** P2: s01f59:p21, s01f29:p33, s01f59:p39. P3 kiểm 2 box khác: s01f29:p1 pp_id=252 (shape4745) và p2 pp_id=122 (shape4746), [job45](http://localhost:8080/tasks/45/jobs/45).
- **Tác động:** phép dịch áp dụng đủ 220 box của lo1; không có nghĩa 220 lỗi đã được kiểm mắt. Trong mẫu P3, số điểm trong p1 tăng 61→113, p2 tăng 547→965; số điểm không phải ground truth và tâm điểm đơn box p2 lệch tăng do bề mặt quan sát.
- **Đề nghị:** truy vết bước chuyển hệ tọa độ/vị trí trong pipeline, đối chiếu cấu hình và dữ liệu đầu vào; giữ sửa để đưa QC, không tăng sửa yaw từ tín hiệu hàng xóm đơn thuần.
- **Đã làm:** tạo lo1_fixed.json; giữ task39 gốc và tạo task45 bản cuối; P3 mở hai box mới sau sửa, chưa thấy lệch XY cùng kiểu rõ trong view hiện tại. Chưa nghiệm thu mọi lỗi E hoặc QC 60 box.
- **Nguyên nhân gốc:** nghi quy trình chuyển tọa độ hoặc model; chưa đủ chứng cứ phân biệt.

## Cập nhật QC từ P4 (d1a040b)

P4 hiện đề xuất Hold lo1 do 6 E6 và 1 E4 trên 9 box mẫu, trong đó mã lỗi còn suy từ thao tác xóa/thêm. Giữ phép sửa XY và Hold chất lượng toàn lô có thể đồng thời đúng. P4 ghi s01f29:p1 E6 suy từ xóa; kiểm XY P3 không xác nhận box này chắc chắn có vật thật.
