# TK-3 · Kích thước Car lo2 ngoài khoảng tham chiếu

- **Mã:** TK-3
- **Batch:** lo2
- **Mức:** nhe (cờ tham chiếu; cần kiểm vật thật)
- **Trạng thái:** mở; chưa xác nhận kích thước thực và chưa có phán quyết Coach
- **Kiểu:** E3, phạm vi box; không kết luận L-SIZE
- **Hiện tượng:** s01f05:p24 có H=1.3742 m <1.4 m; s01f05:p22 có W=2.1494 m >2.1 m. Lệch cận tương ứng 0.0258 m và 0.0494 m; DETAILS CVAT làm tròn H=1.37, W=2.15 m.
- **Bằng chứng:** audit_log dòng dữ liệu 21 và 25 (dòng tệp 22,26), reviewer=P3; nguồn data/lo2/prelabel.json và Bảng 4.3. Đã xem Top/Side/Front và camera frame; chưa đo biên vật thật nên đây là vi phạm khoảng tham chiếu, không chứng minh hai xe có kích thước nhãn sai.
- **Ví dụ:** s01f05:p24 = sidebar2/server shape3896; p22 = sidebar4/server shape3894 trên [job40](http://localhost:8080/tasks/40/jobs/40). pp_id trống đúng nguồn, dùng hình học/mapping để tìm.
- **Tác động:** 2 box Car ngoài bảng được nêu trong ticket; lo2 không có cờ cả lô theo code hiện tại. Không suy rộng tỷ lệ lỗi thật từ mẫu P3 chọn có chủ đích.
- **Đề nghị:** đối chiếu loại xe, LiDAR và ảnh phù hợp. Nếu vật thật hợp lệ ngoài bảng thì đóng cờ tham chiếu; nếu nhãn thiếu/thừa thì sửa từng box rồi rút lại mẫu QC khi bản cuối thay đổi.
- **Đã làm:** giữ nguyên prelabel; P3 kiểm thêm p23/p22 trên phiên bản cuối không sửa. Không tạo lo2_fixed.json giả, không tự scale cả lô.
- **Nguyên nhân gốc:** chưa rõ; giới hạn khoảng tham chiếu hoặc sai số model đều còn khả năng.

## Cập nhật QC từ P4 (d1a040b)

QC P4 bổ sung s04f12:p4: Car rộng 1.631 m <1.70 m (qc.csv, job31 ID32384), mức nhe. Đây là box khác với hai ví dụ P3; giữ phân biệt cờ tham chiếu và kích thước vật thật. P4 hiện đề xuất Release lo2, không đồng nghĩa không còn lỗi lẻ.
