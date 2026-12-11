# TK-1 · Hai nghi vấn box ma Car ở lo3

- **Mã:** TK-1
- **Batch:** lo3
- **Mức:** chinh (P2 đề xuất, chờ P1 duyệt)
- **Trạng thái:** mở; nguồn kiểm mắt P2, P3 chưa tái kiểm hai box này
- **Kiểu:** E6, lỗi lẻ; không kết luận L-OTHER hoặc cả lô hỏng
- **Hiện tượng:** P2 báo 2 box Car không có ô tô tương ứng: s01f33:p24 và s05f24:p15. Chưa có mẫu số của toàn bộ box P2 đã quét để tính tỷ lệ box ma.
- **Bằng chứng:** audit_log dòng dữ liệu 5 và 6 (dòng tệp 6,7), reviewer=P2; commit a97386a. Dòng 5 mô tả cam08/cam09 thấy dải hoa, hàng xe đạp, hàng rào; dòng 6 mô tả cam07/cam08 thấy ngã tư, cọc chắn, xe đạp/xe máy ở khoảng 16.5 m.
- **Ví dụ:** lo3 s01f33:p24 (P2 ghi CVAT #24); s05f24:p15 (P2 ghi #164). Phải tra frame/box và pp_id/hình học; không lấy số sidebar làm p<n>.
- **Tác động:** 2 ca được P2 ghi nhận; có nguy cơ tạo vật cản ma nếu dùng trực tiếp. Không suy ra tỷ lệ lỗi toàn lô hoặc coi P3 đã xem độc lập.
- **Đề nghị:** người giữ task đối chiếu đúng vật thể và camera; xác nhận rồi xóa riêng box ma, kiểm lại toàn frame để tránh xóa xe bị che.
- **Đã làm:** P2 mở và ghi nhật ký; chưa có lo3_fixed.json, chưa xóa box, chưa có trước/sau. P3 đã kiểm 3 box khác của lo3, không thay thế xác minh hai ca này.
- **Nguyên nhân gốc:** nghi model nhầm hàng rào/cụm vật; chưa truy vết, chưa khẳng định.

## Cập nhật QC từ P4 (d1a040b)

P4 hiện ghi QC lo3: 3 E6 và 1 E4 trong 9 box; quan hệ Car bị xóa/Cyclist mới còn suy đoán. Hai box P2 nêu trong ticket không tự đồng nhất với s05f24:p18 P4 nhắc đến. Không cộng trùng hoặc khẳng định thay class từ khoảng cách.
