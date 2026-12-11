# Hướng dẫn làm phần P3

Các tệp hiện là mẫu chờ số liệu thật, chưa phải kết quả lab. Không chép số ví dụ thành bằng chứng. CSV chỉ có tiêu đề để không tạo lượt mở hoặc phép sửa giả.

## 1. Nhận thông tin trước khi làm

- Nhờ P1 gửi mã nhóm, kế hoạch đã khóa và ngân sách từng lô.
- Nhờ P2 gửi `batch_report.json`, `flags.csv` nếu có, giải thích các trường `evidence` và ngưỡng thực tế của script.
- Xin báo cáo/QC Day 24 của nhóm để đối chiếu ít nhất hai điểm yếu.
- Thống nhất một người tổng hợp CSV, những người còn lại gửi thông tin từng lượt. Không cùng sửa một tệp ở nhiều máy.
- Vòng 1 của P3: đọc lo4; vòng 2: mở/sửa lo3; vòng 3: xác minh lo1 và lo2. Đến máy giữ task của lô.

## 2. Lấy số liệu từ đâu

| Nguồn | Lấy gì | Dùng vào đâu |
|---|---|---|
| `ket-qua/batch_report.json` | `lot`, `type`, `flag`, số trong `evidence`, quy tắc phát hiện | Lý do chọn box; báo cáo và ticket. Đây là cảnh báo script, chưa phải xác nhận trực quan |
| `ket-qua/flags.csv` nếu có | Lô, frame, box_id, class, mã E, quy tắc | Tìm box cần kiểm; không đếm số dòng thành số box vì một box có thể có nhiều cảnh báo |
| `data/lo<n>/prelabel.json` | `frames`, `label`, x/y/z, length/width/height/yaw, pp_id nếu có | Đối chiếu box và tính khoảng cách, đáy box; đây là bản gốc |
| CVAT trên máy giữ lô | Hình dạng/vị trí box so với LiDAR; camera để xác nhận đầu–đuôi, che khuất | Kết quả xem thật trong audit_log; mô tả bằng chữ, không đưa ảnh vào fork |
| P2 và lệnh sửa thực tế | Tệp đầu vào/đầu ra, tham số, phạm vi, số box đã đổi | fix_log |
| `ket-qua/batch_report_sau_sua.json` và kết quả đo của P2 | Cùng chỉ số sau sửa, cùng phạm vi và cách tính với bản trước | before/after; giữ hay hoàn tác |
| Người xác minh vòng 3 | Frame/box khác đã xem, mã vai, kết quả | rechecked và các dòng audit riêng |
| P4 và `ket-qua/qc.csv` hoàn thiện | Kết quả QC trên phiên bản cuối | Báo cáo cuối, không tính vào 40 lượt điều tra |

Định danh `p7` nghĩa là phần tử thứ 7 (đếm từ 1) trong danh sách box của frame ở đúng tệp JSON đang xét. Mở JSON lấy `pp_id` của phần tử đó để tìm thuộc tính tương ứng trong CVAT; không coi p7 là ID nội bộ CVAT. Sau khi xóa box, p<n> có thể đổi: ghi rõ tệp/phiên bản và pp_id trong note. Box bị bỏ sót E5 chưa có p<n>: dùng định danh ghi chú nhất quán và mô tả vị trí, không bịa pp_id.

## 3. Điền audit_log.csv mỗi lần mở box

| Cột | Cách điền |
|---|---|
| lot | lo1 ... lo6 |
| frame | Tên thật dạng sSSfII, lấy từ báo cáo/JSON/CVAT |
| box_id | p<n> từ đúng frame và đúng phiên bản JSON; ghi pp_id trong note nếu có |
| class | Car, Truck, Bus, Cyclist hoặc Pedestrian; nếu sai class, ghi class gốc và giải thích class đúng trong note |
| pass | Nhóm thống nhất dùng 1/2/3 cho vòng T4; dùng T1 nếu lượt T1 thuộc 6 lô hôm nay |
| reviewer | P1 ... P5, người thực sự mở xem |
| opened | Y nếu đã mở; N chỉ cho ghi chú chưa mở. Mở lại vẫn tạo dòng mới với Y |
| code | OK nếu đã kiểm và không thấy lỗi; E1 ... E8 khi thấy lỗi; để trống nếu chưa xác định. Không ghi L-Z/L-SIZE vào cột này |
| level | nang / chinh / nhe theo đánh giá thật; để trống khi OK hoặc chưa kết luận |
| scope | Ghi phạm vi theo thống nhất nhóm, ví dụ box; nghi lỗi cả class/lô thì giải thích trong note và chờ xác nhận |
| fixed | Y nếu lỗi ở box này đã được sửa và có bằng chứng; N nếu chưa sửa. Không tự đổi Y chỉ vì đã có lệnh sửa |
| note | Lý do mở, điều nhìn thấy, số đo/đơn vị, góc nhìn, tệp gốc hay bản sửa, pp_id nếu có; chưa đủ bằng chứng thì ghi rõ |

Mã: E1 ngược hướng; E2 lệch đáy/mặt đất; E3 kích thước; E4 sai class; E5 thiếu box; E6 box ma; E7 lệch tâm; E8 occluded sai. Một lượt có nhiều lỗi: giữ một dòng cho lượt đó, chọn mã chính và ghi các mã phụ vào note để không đếm thêm lượt giả.

Ví dụ GIẢ ĐỊNH, chỉ để hiểu định dạng, không chép vào bài:

```csv
lo3,s01f02,p7,Car,2,P3,Y,E2,chinh,box,N,"VÍ DỤ GIẢ ĐỊNH: bản gốc; đáy -1.30 m; đất -1.72 m; chênh +0.42 m; view bên thấy box cao"
```

Dấu phẩy trong nội dung ô phải được đặt trong dấu ngoặc kép. Giữ nguyên tiêu đề và số cột. Lưu UTF-8. Có thể mở bằng Excel nhưng giữ định dạng CSV và kiểm lại bằng lệnh dưới:

```powershell
python scripts/audit_report.py ket-qua/audit_log.csv
```

Đọc `opened` là tổng lượt, `budget_left` là lượt còn lại, `opened_by_lot` để so với kế hoạch. Các thống kê code là số dòng ghi nhận, không tự động là tỷ lệ lỗi của cả lô. Cảnh báo script không tốn lượt; QC riêng T6 không ghi chung nhật ký điều tra.

## 4. Điền fix_log.csv sau mỗi phép sửa

Yêu cầu P2 gửi nguyên lệnh sửa và thông báo số box đã đổi/xóa. Mỗi phép sửa một dòng, kể cả phép thử bị hoàn tác: ghi rõ kết quả và bản nào được giữ.

| Cột | Cách điền |
|---|---|
| lot | Lô thực sự được sửa |
| scope | Cả lô / class / danh sách box, đúng theo lệnh đã chạy |
| class | Class bị tác động; nếu nhiều class thì liệt kê rõ |
| param | Tham số thực tế như dz, dx, dy, dyaw, scale_l, scale_w, scale_h, drop; nhiều tham số thì ngăn bằng dấu chấm phẩy |
| value | Giá trị tương ứng; dịch tính bằng m, dyaw theo radian của công cụ, scale là hệ số |
| reason | Số liệu và đối chiếu dẫn đến phép sửa; thêm đường dẫn đầu vào/đầu ra nếu cần |
| n_boxes | Số box thực sự bị tác động từ kết quả công cụ; không lấy tổng số cảnh báo thay thế |
| before | Tên chỉ số, giá trị, đơn vị, số mẫu/phạm vi từ bản trước |
| after | Cùng chỉ số/cách tính/phạm vi trên bản sau; ghi giữ hay hoàn tác |
| rechecked | Ít nhất 2 box khác dùng xác minh sau sửa, kèm frame, box_id, tệp cuối, reviewer và kết quả |

Nếu chưa xác minh thì ghi chờ xác minh, không ghi đạt. Từng lần mở xác minh vẫn phải có dòng riêng trong audit_log và tính ngân sách. Nhờ P2 chạy lại:

```powershell
python src/batch_checks.py data --fixed ket-qua --out ket-qua/batch_report_sau_sua.json
```

Không sửa lô để có dòng nhật ký. Nếu không có phép sửa, giữ CSV chỉ có header và nêu lý do trong báo cáo.

## 5. Điền model_defect_report.md

1. Tóm tắt 3–5 câu: kết quả thực sự, lô/class nào, kiểu lỗi, số đo, phép sửa và phần chưa chắc.
2. Bảng class × khoảng cách × lô: thống nhất mỗi ô là `k/n box lỗi trong mẫu đã xem`, k = số box lỗi duy nhất, n = số box duy nhất đã xem trong nhóm đó. Một box xem lại không tăng n; nhiều mã E trên cùng box không tăng k. Không dùng mẫu điều tra có chủ đích để suy ra tỷ lệ lỗi toàn lô.
3. Khoảng cách ngang `r = sqrt(x*x + y*y)` từ đúng phiên bản JSON. Chia r < 15; 15 <= r < 30; 30 <= r <= 50 (m). Chưa xem ghi `chưa xem`, không ghi 0. Mẫu thiếu box E5 không nằm trong mẫu các box có sẵn: mô tả riêng số vật bỏ sót và phạm vi tìm kiếm.
4. Nguồn số: ghi tệp + frame/box hoặc dòng CSV, phiên bản trước/sau. Tách mẫu audit và QC nếu hai mẫu có cách chọn khác nhau; không gộp trùng box.
5. Nguyên nhân: nhãn / model / cảm biến / quy trình, kèm bằng chứng. Thiếu căn cứ thì ghi giả thuyết chưa xác nhận. Lệch z một mình chưa chứng minh lỗi cảm biến.
6. Day 24: lấy ít nhất hai điểm yếu thật từ báo cáo/QC ngày đó, so cùng mã lỗi hoặc class, dẫn số và nguồn. Chưa có báo cáo thì xin nhóm, không tự viết số.
7. Chưa xem: liệt kê phạm vi chưa kiểm và lý do (ngân sách, thiếu mẫu...).

Script starter chưa tự xuất bảng lỗi theo khoảng cách. Nếu cần thống kê toàn bộ dữ liệu, nhờ P2 xuất bảng từ đúng JSON và quy tắc; ghi rõ đó là tỷ lệ cảnh báo script, tách khỏi lỗi đã xác nhận bằng mắt.

## 6. Hoàn thiện ba ticket

Mở TK-1.md, TK-2.md, TK-3.md; thay TK-<số> ở tiêu đề và trường Mã bằng số thật. Mỗi ticket một vấn đề có bằng chứng, không mặc định rằng phải có ba lô hỏng.

- Batch: lô thật; Mức: chọn một mã nang/chinh/nhe; Trạng thái giữ mở, không tự ghi Coach tiếp nhận.
- Kiểu: chọn một mã L-* nếu đã chứng minh lỗi cả lô, hoặc E1–E8 cho lỗi lẻ.
- Hiện tượng: câu ngắn có số, đơn vị và phạm vi.
- Bằng chứng: đường dẫn báo cáo, chỉ số, dòng audit/QC, mô tả camera bằng chữ; không đính kèm ảnh.
- Ví dụ: frame + box_id + phiên bản JSON/pp_id để tìm lại.
- Tác động: số box biết chắc; nếu chỉ có mẫu thì ghi k/n trong mẫu, không khẳng định toàn lô.
- Đề nghị: việc đội model nên kiểm/sửa, gắn với bằng chứng.
- Đã làm: tệp sửa, tham số thật, số trước/sau, phần còn lại; chưa sửa thì ghi rõ.

## 7. Bàn giao cuối chặng

```powershell
python scripts/audit_report.py ket-qua/audit_log.csv
python -m labkit --checkpoint audit
```

Checkpoint audit kiểm cả đầu ra của các vai khác; thiếu T1/kế hoạch/báo cáo script không đồng nghĩa CSV P3 sai. Labkit chỉ kiểm cấu trúc, không xác nhận số liệu đúng. Bàn giao cho P1/P4 tổng lượt theo lô, phép sửa giữ/hoàn tác, các điểm chưa xác minh; gửi P5 số liệu slide. Không commit ảnh VF, LiDAR, ZIP hoặc mật khẩu. Viết báo cáo cá nhân tại report/team/<MSSV>_<HoTen>.md và trả lời ba câu exit ticket theo ngay-25/phieu-ca-nhan.md.
