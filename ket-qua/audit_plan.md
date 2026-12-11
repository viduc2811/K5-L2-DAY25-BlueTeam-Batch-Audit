# Kế hoạch kiểm định · Nhóm 024

P1 chuẩn bị để nhóm rà. Các giả thuyết và ngưỡng dưới đây được chọn trước khi chạy script đo cả lô. Tại T2, nhóm dùng số box theo class và danh sách frame để xác định class đủ mẫu.

## 1. Giả thuyết

- H1 · L-Z. Một lô có đáy box Car lệch cùng chiều so với mặt đất. Bác bỏ nếu độ lệch tuyệt đối của trung vị không vượt 0,30 m hoặc dưới 60% box đo được lệch cùng chiều quá 0,30 m.
- H2 · L-SIZE. Một lô có một chiều của box Car bị phóng to hoặc thu nhỏ đồng loạt. Bác bỏ nếu không chiều nào đồng thời có trung vị lệch quá 15% so với Car tham chiếu và dưới 70% box nằm trong khoảng hợp lý của chiều đó.
- H3 · L-YAW. Cyclist trong một lô thường ngược hướng với Car gần nhất. Bác bỏ nếu trong những cặp cách nhau không quá 8 m, dưới 60% Cyclist lệch yaw quá 135° hoặc tỷ lệ này cao hơn trung vị các lô đủ mẫu dưới 20 điểm phần trăm. Xác minh ít nhất hai box bằng ảnh camera trước khi kết luận.

## 2. Thống kê sẽ tính

| Chỉ số | Theo class | So với | Ngưỡng cảnh báo dự kiến |
| --- | --- | --- | --- |
| Trung vị đáy box và tỷ lệ lệch cùng chiều | Từng class | Mặt đất quanh box và đáy tham chiếu trong README | Áp dụng H1, ghi số box có ước lượng mặt đất |
| Trung vị dài, rộng, cao và tỷ lệ trong khoảng | Từng class | Bảng 4.3 và các lô còn lại | Áp dụng H2 cho Car, ghi tỷ lệ theo từng chiều |
| Trung vị độ lệch tâm XY so với tâm điểm LiDAR trong box | Từng class | Các lô còn lại, đối chiếu hướng lệch trên mẫu | Trên 0,30 m và cao hơn trung vị các lô đủ mẫu ít nhất 0,15 m |
| Tỷ lệ Cyclist ngược chiều Car gần nhất | Cyclist | Car trong 8 m và các lô còn lại | Áp dụng H3, ghi số cặp hợp lệ |
| Số và tỷ lệ box bị cảnh báo theo từng mã E | Từng class | Cùng class ở các lô khác | Dùng để chọn mẫu và kiểm tra xem lỗi có lặp hay không |

Dùng ngưỡng cảnh báo cho class có ít nhất 20 box đủ điều kiện đo. Với H3, dùng ít nhất 15 cặp hợp lệ. Ghi riêng số mẫu dưới ngưỡng và lý do thiếu phép đo. P2 đối chiếu công thức với README và kiểm tra vài giá trị bằng phép tính tay trước khi dùng kết quả để chọn mẫu.

## 3. Ngân sách 40 lần mở box

Cột **T1 đã mở** chỉ đếm các lượt cả nhóm mở box thuộc `lo1`–`lo6` trong T1. Lượt kiểm tra frame Day 24 `s01f00` ở job riêng không tính vào 40. P1 báo đã mở 2 lượt và P2–P5 mỗi người đã mở 1 lượt, tổng cộng 6. Tạm phân theo máy giữ task ban đầu: P1 mỗi lô `lo1`, `lo2` một lượt, P2–P5 mỗi người một lượt ở `lo3`–`lo6` theo thứ tự. Đối chiếu lô thực tế với nhật ký trước khi khóa kế hoạch.

| Batch | T1 đã mở | Vòng 2 | Vòng 3 | Dự phòng | Tổng |
| --- | ---: | ---: | ---: | ---: | ---: |
| lo1 | 1 | 3 | 2 | 1 | 7 |
| lo2 | 1 | 3 | 2 | 0 | 6 |
| lo3 | 1 | 3 | 2 | 1 | 7 |
| lo4 | 1 | 3 | 2 | 0 | 6 |
| lo5 | 1 | 3 | 2 | 1 | 7 |
| lo6 | 1 | 3 | 2 | 1 | 7 |
| **Cộng** | **6** | **18** | **12** | **4** | **40** |

Lượt mở đầu ở vòng 2, theo phân công nhóm 5 người trong `TEAM.md`:

| Người | Lô | Lượt mở đầu |
| --- | --- | ---: |
| P1 | `lo6` | 1 |
| P2 | `lo1`, `lo2` | 2, mỗi lô 1 |
| P3 | `lo3` | 1 |
| P4 | `lo4` | 1 |
| P5 | `lo5` | 1 |
| **Cộng** | **6 lô** | **6** |

Sáu lượt mở đầu nằm trong 18 lượt của vòng 2. Vòng 2 còn tối đa 12 lượt để mở thêm khi có lý do, theo hạn mức của từng lô trong bảng trên.

P3 ghi từng lượt T1 vào `audit_log.csv` với lô, frame, box và mã vai thực tế. Nếu phân bố theo lô khác bảng trên, cập nhật các dòng lô và phân lại dự phòng để tổng vẫn là 40. Hiện còn 34 lượt, gồm 18 lượt vòng 2, 12 lượt vòng 3 và 4 lượt dự phòng. Trong vòng 2, chọn tối đa ba box cho cảnh báo cần xác nhận, ưu tiên khác frame và cùng class. Với lô không có cảnh báo đáng kể, rút hai box thuộc hai frame bằng seed `024`. Vòng 3 dùng ít nhất hai box khác cho mỗi lô đã sửa. Mỗi lượt ghi `opened=Y` và mã vai vào `audit_log.csv`.

## 4. Khi nào dừng, khi nào kết luận

- Giữ cảnh báo là giả thuyết cho đến khi có mẫu đủ lớn, độ lệch nổi bật so với cùng class ở các lô khác và ít nhất hai box khác frame cho thấy cùng kiểu lỗi. Với L-YAW, hai box xác nhận phải có ảnh camera đủ rõ.
- Dừng kiểm tra một cảnh báo khi có đủ bằng chứng hoặc đã mở ba box mà vẫn chưa phân biệt được lỗi cả lô. Ghi phần còn thiếu vào nhật ký để xem xét Hold sau QC.
- Nếu thống kê không vượt ngưỡng và hai box rút ngẫu nhiên không cho thấy lỗi lặp, ghi nhận chưa thấy lỗi cả lô. Sau mỗi phép sửa, chạy lại đúng chỉ số và kiểm tra hai box mới. Hoàn tác nếu lô xấu đi.

## 5. Thay đổi sau khóa

Ghi giờ, nội dung thay đổi và lý do vào mục này.
