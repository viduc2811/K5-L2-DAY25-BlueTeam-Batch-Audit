# Báo cáo cá nhân Day 25 · Vi Thanh Đức

- MSSV `2A202603051`, nhóm `024`, vai `P1`.
- Phụ trách kế hoạch kiểm định, mã lỗi và tiêu chí kết luận. Tạo task CVAT 46 cho `lo1` và task 47 cho `lo2`.
- Bằng chứng đã có trong [báo cáo T1](../../ket-qua/prelabel_report.md) và [kế hoạch T2](../../ket-qua/audit_plan.md).

| Phần | Kết luận tạm thời và bằng chứng | Việc còn lại |
| --- | --- | --- |
| T1 · `s01f00` | Đã lưu dịch tâm XY cho `pp_id` 6–9 trên job CVAT 49. Công sửa là 2,0 điểm. `checks.py` giảm từ 11 xuống 7 cờ. | Rà bằng camera bốn ứng viên thiếu box từ đối chiếu v1. |
| T4 vòng 1 · `lo1`, `lo2` | Chờ báo cáo đo cả lô. | Đối chiếu chỉ số theo class, số mẫu và mức lệch giữa các lô trước khi chọn box. |
| T4 vòng 2 · `lo6` | Chờ vòng kiểm tra trên máy giữ `lo6`. | Ghi lượt mở và bằng chứng. Nếu sửa, ghi phép sửa và chỉ số trước, sau. |
| T4 vòng 3 · `lo5` | Chờ kết quả xử lý của vòng 2. | Nếu đã sửa, kiểm tra ít nhất hai box khác và ghi kết quả. |
| Cảnh báo từng nghi nhầm | `p8` (`pp_id=7`) chênh tâm 0,231 m so với v1, nhưng lệch 0,348 m so với trung điểm vùng điểm LiDAR trong box. | Rà lại vật trong camera nếu cần xác nhận thêm. |
| Box đổi từ giữ sang sửa | Sửa `pp_id=7` sau khi đo trên LiDAR. Độ lệch giảm từ 0,348 m xuống 0,069 m và cờ E7 biến mất. | Kiểm tra lại trên job CVAT 49. |

Điều thay đổi sau khi Coach công bố đáp án: chờ T7.

## Exit ticket

1. Lỗi cả lô lặp theo cùng một kiểu trên nhiều box, còn lỗi một box có thể xuất hiện đơn lẻ. Với `L-Z`, đo trung vị của `z − h/2 − ground_z` theo class và ghi tỷ lệ box lệch cùng chiều quá 0,30 m. Đối chiếu cùng class ở lô khác và kiểm tra các box ở những frame khác nhau.
2. Dùng cùng một chỉ số trước và sau khi sửa, chẳng hạn trung vị độ lệch đáy của Car so với mặt đất. Giữ phép sửa khi độ lệch giảm và ít nhất hai box khác xác nhận đáy đã khớp hơn. Hoàn tác nếu phép sửa làm lô tệ hơn. Chờ số đo thực tế của T4 để điền ví dụ trước và sau.
3. Nếu chỉ còn 7 box đủ điều kiện, xem cả 7, chọn **Hold** và ghi `qc_shortfall` trong `ket-qua/diagnosis.json`, ví dụ `Còn 7 box trong bán kính 50 m sau sửa`. Giữ Hold đến lúc nộp.
