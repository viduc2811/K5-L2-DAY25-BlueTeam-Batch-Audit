# Báo cáo cá nhân Day 25 · Nguyễn Minh Hiếu

**MSSV** `2A202603091` · **Lớp** K5-L2 · **Nhóm** 024 · **Vai trò** P4

Tôi phụ trách rút mẫu, đối chiếu các job CVAT và tổng hợp quyết định. Tôi dùng seed dạng chuỗi `024` để rút 60 box trong bán kính 50 m. Ba lô lo1, lo4 và lo6 dùng tệp đã sửa. Ba lô còn lại dùng nhãn gốc.

## Kết quả kiểm tra

Tôi đối chiếu 6 job với danh sách mẫu theo lô, frame, chỉ số box và ID trên CVAT. Trong 60 box ban đầu, 34 box bị xóa, 13 được chỉnh và 13 giữ nguyên. Có thêm 3 Cyclist ở lo1 và lo3. Các box mới không thuộc mẫu ban đầu.

| Vòng | Lô theo phân công | Bằng chứng từ hồ sơ nhóm |
|---|---|---|
| 1 | lo5 | Script không cảnh báo cả lô. QC phát hiện 9 box thừa và một Car ngược hướng. |
| 2 | lo4 | 135 Car có kích thước nhỏ đồng loạt. Sau khi tăng cả ba chiều 20% và giữ đáy, tỷ lệ trong Bảng 4.3 tăng từ 0% lên 74%. Nhật ký ghi P2 thực hiện sửa. |
| 3 | lo3 | Job 32 có 4 ID bị xóa và 2 Cyclist mới. Tại s05f24:p18, hai Cyclist nằm gần Car bị xóa. Cần phân biệt sai lớp với box thừa. |

Nhật ký hiện chưa có dòng T1 mang mã P4. Các số liệu T4 trên được tổng hợp từ tài liệu nhóm. Không tính lượt QC vào ngân sách mở box.

## Điều làm thay đổi quyết định

Sau khi kiểm lo5, tôi nghiêng về Rework vì 9/10 box thừa. Riêng Car s05f19:p25 cần giữ lại và xoay khoảng 179°. Khi so sánh cả 6 lô, tôi thấy lo1 mất 7/9 ID và lo6 mất 10/13 ID. Tôi đề xuất Hold cả ba lô để xác minh các lần xóa có cùng nguyên nhân hay không. Các sửa đổi trên job QC riêng chưa được áp vào nhãn đầy đủ.

## Kết quả đề xuất

Tôi đề xuất Release lo2, lo3 và lo4, tạm giữ lo1, lo5 và lo6. Ngoài 9 box thừa đã xác nhận ở lo5, mã lỗi của 25 box bị xóa ở các lô khác được suy ra từ thay đổi trên CVAT. Cần xác minh lý do xóa trước khi kết luận nguyên nhân chung. Xem [phiếu QC](../../ket-qua/qc.csv) và [bảng quyết định](../../ket-qua/decision.md).

## Exit ticket

1. Một box ngược hướng là lỗi E1. Muốn kết luận lỗi cả lô cần đo trên nhiều box và đối chiếu với các lô khác. Ví dụ lo6 có 178 box đo được mặt đất, trung vị đáy cao hơn 0,535 m và 76% lệch quá 0,30 m. Đây là bằng chứng cho L-Z.
2. Tôi giữ phép hạ lo6 xuống 0,43 m vì trung vị giảm từ 0,535 m xuống 0,105 m. P2 kiểm ba box khác và ghi độ lệch 0,11 m, 0,16 m và −0,13 m. Cả ba đều nằm trong ngưỡng ±0,30 m. Nếu chỉ số xấu đi hoặc tạo lệch ngược có hệ thống, tôi sẽ hoàn tác.
3. Nếu chỉ còn 7 box đủ điều kiện, kiểm cả 7, bù mẫu từ lô khác nếu có thể, giữ Hold đến khi nộp và ghi lý do vào `qc_shortfall` trong `diagnosis.json`. Ghi số lượng thực tế và quyết định trong `decision.md`.
