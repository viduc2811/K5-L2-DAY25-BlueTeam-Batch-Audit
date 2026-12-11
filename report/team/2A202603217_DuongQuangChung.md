# Báo cáo cá nhân Day 25 · Dương Quang Chung

**MSSV** `2A202603217` · **Lớp** K5-L2 · **Nhóm** 024 · **Vai trò** P3

## Phần việc và bằng chứng

Tôi phụ trách tổng hợp nhật ký mở box, ngân sách, báo cáo lỗi model và ba ticket. Theo phân công năm người, P3 đọc báo cáo lo4 ở vòng 1, kiểm lo3 ở vòng 2 và kiểm chéo lo1/lo2 ở vòng 3. Phần tổng hợp sáu lô nhận bằng chứng của các thành viên khác, không đồng nghĩa P3 tự kiểm mắt cả sáu lô.

Tôi sử dụng AI hỗ trợ thao tác CVAT và tổng hợp số liệu theo yêu cầu. Các dòng P3 ghi rõ AI thao tác thay vai; đây không phải một lượt kiểm độc lập bổ sung của người học. Không tính thao tác tạo task hoặc chạy script là lượt soi. Không nhận các quan sát P2/P4 thành quan sát riêng của P3.

- `ket-qua/audit_log.csv`: 11 lượt P3, gồm lo3=3, lo1=4, lo2=4. Gộp với 17 lượt P2, hiện có 28/40 lượt đã ghi.
- `ket-qua/fix_log.csv`: giữ thông tin sửa của P2, bổ sung hai box mới P3 đã xem sau sửa lo1 vào `rechecked`.
- `ket-qua/model_defect_report.md`: phân biệt cờ script, quan sát CVAT của P3 và số liệu P2/P4; đối chiếu hồ sơ Day24; tổng hợp QC mới nhất và phần chưa xác nhận.
- `ket-qua/tickets/TK-1.md`: hai nghi vấn E6 lo3 do P2 ghi nhận; P3 chưa tái kiểm hai ca này.
- `ket-qua/tickets/TK-2.md`: L-XY lo1 đã sửa và có hai box mới kiểm lại bởi AI thay vai P3.
- `ket-qua/tickets/TK-3.md`: kích thước Car lo2 ngoài khoảng Bảng 4.3, chưa đo kích thước vật thật.

## Phiếu cá nhân

| Phần | Kết luận trong hồ sơ P3 | Bằng chứng | Cần xem thêm gì, làm gì tiếp |
|---|---|---|---|
| T1 · Frame đo mốc đối chiếu | Không có bằng chứng P3 trực tiếp làm T1. Tôi dùng kết quả nhóm làm mốc công sửa. | `prelabel_report.md`: s01f00, công pre-label→v1 là 8,0; bản sau sửa→v1 còn 6,5; đây là kết quả nhóm, không phải lượt P3. | Không biến lời báo đã mở box T1 thành dòng audit khi thiếu frame/box thật. |
| Vòng 1 · lo4 | Dấu hiệu kích thước thu nhỏ đồng loạt, khác các box nhỏ lẻ ngoài bảng. | 135/135 Car bản gốc ngoài ít nhất một khoảng Bảng 4.3; tỷ lệ trung vị dài/rộng/cao so Car điển hình 0,801/0,826/0,822. Sau scale 1,2 giữ đáy, tỷ lệ trong bảng 74%. P2 đã bổ sung 3 ca xem trực tiếp. | P3 chỉ đọc số liệu lo4, không nhận là đã tự xem. Hai box xác minh T4 sau sửa còn thiếu trong nhật ký; QC P4 là bước riêng. |
| Vòng 2 · lo3 | Chưa có bằng chứng lỗi cả lô. Một Car ngoài khoảng tham chiếu không đủ để sửa toàn lô. | AI đã mở s01f33:p1, p2 và p4. p4 có L=3,7782 m, W=1,6095 m, dưới cận 3,8/1,7 m. P2 báo hai E6 ở các box khác trong TK-1. | Chưa đo kích thước vật thật hoặc xác nhận đầu–đuôi Cyclist; không gọi các ca còn phân vân là OK. |
| Vòng 3 · lo1 và lo2 | Lo1: phép dịch XY có cơ sở để giữ, nhưng chưa chứng minh lô đạt QC. Lo2: bản cuối giữ nguyên, vẫn có cờ kích thước lẻ. | Lo1 task45: s01f29:p1/p2 khác các box P2 xác nhận; norm median XY 0,213→0,042 m. Lo2 task40: kiểm thêm s01f05:p23/p22; p22 rộng 2,1494 m so cận 2,1 m. | Sau QC, Hiếu đề xuất Hold lo1 do nghi E6/E4 còn lại; không đồng nhất sửa xong XY với hết mọi lỗi. Lo2 được P4 đề xuất Release. |
| Một cảnh báo script tôi cho là có thể nhầm | Quy tắc mẫu so đáy box với REF_BASE từng class từng báo L-Z cho lo3, nhưng đây chưa phải bằng chứng cả lô sai độ cao. | P2 thay bằng mặt đất đo tại chỗ, ngưỡng 0,30 m; lo3 không còn cờ L-Z. Ở s01f33:p4, ước lượng mặt đất cục bộ cũng có thể bị nền/vật quanh box ảnh hưởng. | Tôi xem đây là cảnh báo không đủ cơ sở, không khẳng định box đúng chỉ vì code mới hết cờ. |
| Một box định giữ nhưng xem kỹ phải sửa | Chưa có trường hợp P3 thực sự sửa một box sau quyết định giữ. Không ghi trải nghiệm sửa tay chưa diễn ra. | Trường hợp gần nhất: s01f05:p22 lo2 được ghi E3 tham chiếu sau kiểm DETAILS W=2,15 m; chưa sửa vì chưa đo vật thật. | Xác minh loại xe và kích thước thật trước khi quyết định sửa hoặc đóng cảnh báo. |

## Điều thay đổi sau khi đối chiếu bằng chứng

Tôi chuyển từ nhận định “lo1 đã hết cờ XY nên đưa qua QC” sang “phép sửa XY có cơ sở giữ, nhưng quyết định chất lượng toàn lô cần bằng chứng riêng”. Trong mẫu 9 box lo1, P4 hiện ghi 6 E6 và 1 E4, trong đó mã lỗi còn suy từ thao tác xóa/thêm và cần xác minh. Do đó tôi ghi nhận đề xuất Hold của P4, không tự chuyển thành Release chỉ vì chỉ số XY giảm.

Số điểm trong Car s01f29:p2 tăng từ 547 lên 965 sau sửa, nhưng độ lệch tâm điểm của riêng box tăng 1,010→1,205 m. Điều này cho thấy LiDAR nhìn một phần bề mặt và tập điểm thay đổi theo box; không thể coi mọi chỉ số tự động là ground truth tâm xe.

Chưa có nội dung đáp án Coach hoặc kết quả phản biện T7–T8 trong repo tại lúc hoàn thiện báo cáo này. Tôi chưa ghi nhận hay tự tạo nội dung “sau khi biết đáp án”. Nếu nhóm đổi phán quyết sau phản biện, dùng `verdict_revised.json` và không sửa diagnosis đã khóa.

## Exit ticket

1. **Lỗi cả lô và lỗi một box:** lỗi cả lô là sai lệch lặp có hệ thống trên nhiều box/class và cần đối chiếu với các lô khác; lỗi một box chưa chứng minh lặp hệ thống. Ví dụ L-XY lo1 có vector trung vị độ lệch tâm điểm (−0,150; +0,151) m, norm 0,213 m trên 144 box đủ ít nhất 30 điểm; P2 mở ba box thấy lệch cùng kiểu khoảng 0,57 m. Đây là chỉ số thay thế cần kiểm hình học, không phải độ lệch tâm vật thật. Ngược lại, W=2,1494 m của riêng lo2 s01f05:p22 chỉ là cờ E3 tham chiếu, không đủ kết luận L-SIZE.
2. **Giữ hay hoàn tác phép sửa:** tôi đề nghị giữ phép dịch lo1 dx=−0,45 m, dy=+0,37 m vì norm của vector trung vị giảm 0,213→0,042 m và không còn cờ L-XY. Hai box khác với các box xác nhận của P2 là s01f29:p1 (pp_id=252) và p2 (pp_id=122), đã xem đúng bản cuối trên task45. Số điểm trong box tăng 61→113 và 547→965 nhưng không dùng riêng con số này để nghiệm thu mọi lỗi. Nếu view đối chiếu hoặc QC cho thấy phép sửa làm lệch ngược có hệ thống, hoàn tác về prelabel gốc rồi thử lại trên bản tạm; không ghi đè bản gốc. Việc giữ phép sửa không thay quyết định Hold hiện tại của P4 cho lo1.
3. **Chỉ còn 7 box đủ QC:** xem hết 7 box, chọn **Hold**, ghi `qc_shortfall` trong `ket-qua/diagnosis.json` và số lượng/lý do trong `decision.md`; giữ Hold đến lúc nộp. Rút bù từ lô khác để đạt tổng 60 nếu còn đủ box; nếu tổng cả sáu lô dưới 60 thì xem hết và ghi số thực tế. Không tự điền một box thứ tám hoặc đếm box trùng để đạt ngưỡng.
