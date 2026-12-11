# Quyết định QC sau sửa · Nhóm 024

**Đề xuất Release lo2, lo3, lo4 và Hold lo1, lo5, lo6.** Ba lô tạm giữ có tỷ lệ xóa từ 77% đến 90%. Cần xác minh nguyên nhân trước khi coi đây là lỗi riêng từng lô hoặc lỗi chung của model.

P4 đã review 60 box trong bán kính 50 m. Dùng `random.seed("024")` với mã nhóm dạng chuỗi.

`python scripts/qc_sample.py draw data --group 024 --fixed ket-qua --out ket-qua/qc.csv`

| Lô | Quyết định | Cờ gốc | Mẫu | chinh | nang | nhe | OK | Nguyên nhân dự kiến | Mã lỗi trong mẫu |
|---|---|---|---:|---:|---:|---:|---:|---|---|
| lo1 | Hold | L-XY | 9 | 7 | 0 | 0 | 2 | model | E4 × 1, E6 × 6 |
| lo2 | Release | L-NONE | 10 | 4 | 0 | 1 | 5 | — | E3 × 1, E6 × 3, E7 × 1 |
| lo3 | Release | L-NONE | 9 | 5 | 0 | 0 | 4 | — | E4 × 1, E6 × 3, E7 × 1 |
| lo4 | Release | L-SIZE | 9 | 4 | 0 | 0 | 5 | — | E1 × 2, E6 × 1, E7 × 1 |
| lo5 | Hold | L-NONE | 10 | 10 | 0 | 0 | 0 | model | E1 × 1, E6 × 9 |
| lo6 | Hold | L-Z | 13 | 11 | 0 | 0 | 2 | model | E1 × 1, E6 × 10 |

## Căn cứ theo lô

**lo1 · Job 30** — Độ lệch XY ban đầu 0,213 m trên 144 box. Sau sửa, trung vị dịch tối ưu còn (0,00, −0,05) m. Sáu lần xóa nghi E6 và một Car có thể đổi thành Cyclist. Cần xác nhận lý do xóa trước khi quy lỗi cho lô.

**lo2 · Job 31** — Ba lần xóa nghi E6 chiếm 30%, không vượt ngưỡng lặp. Cyclist s01f44:p23 dịch 0,466 m. Không có dấu hiệu lệch tâm đồng loạt.

**lo3 · Job 32** — Ba lần xóa nghi E6 tương tự lo2. Tại s05f24:p18, một Car bị xóa gần hai Cyclist mới. Cần đối chiếu với TK-1 khi tổng hợp lỗi model. Không thấy sai lệch riêng của lô.

**lo4 · Job 33** — Sau khi tăng ba chiều Car 20% và giữ đáy, tỷ lệ trong Bảng 4.3 tăng từ 0% lên 74% trên 135 Car. Hai lỗi yaw thuộc hai lớp khác nhau. Không có mã lỗi nào vượt 30%.

**lo5 · Job 29** — P4 xác nhận 9 box thừa trên 4 frame. Car s05f19:p25 đổi yaw 179,0°. Tỷ lệ xóa cũng cao ở lo1 và lo6. Cần phân biệt lỗi model chung với lỗi riêng của lo5 trước khi trả lô.

**lo6 · Job 34** — Trung vị độ cao đáy giảm từ 0,535 m xuống 0,105 m sau khi hạ 0,43 m. Có 10 lần xóa trên 13 box. Cần xác minh nguyên nhân xóa, chưa có căn cứ quy cho phép sửa Z.

## Cách đọc kết quả

Đối chiếu 60 ID ban đầu với 6 job QC. Có 34 ID bị xóa, 13 box được chỉnh và 13 box giữ nguyên. Ba Cyclist mới nâng số box còn trên các job từ 26 lên 29. Không cộng 3 box mới vào mẫu. Các thao tác trên job QC riêng chưa thay đổi tệp nhãn đầy đủ.

P4 xác nhận 9 E6 ở lo5. Với 25 ID bị xóa ở các lô khác, tạm ghi 23 E6 và 2 E4 theo vị trí Cyclist mới. Không thể khẳng định quan hệ thay thế chỉ từ tọa độ. E1 dựa trên góc đổi trên 90°, E7 dựa trên dịch tâm XY trên 0,30 m. Tạm xếp các lỗi này ở mức chinh. Một Car ngoài khoảng rộng tham chiếu được ghi E3 nhẹ. OK gồm 13 box giữ nguyên và 5 chỉnh sửa nhỏ dưới ngưỡng.

Theo README, một mã lặp trên 30% là tín hiệu cần đối chiếu. Chỉ Rework nếu lỗi còn lặp rõ hơn hẳn các lô khác. Nếu xác nhận lỗi chung của model, ghi báo cáo lỗi model và Release. Khi chưa phân biệt được, chọn Hold. Nguyên nhân model ở ba lô Hold là giả thuyết. Cả 6 lô đều hết cờ script sau sửa. Các cột flag và type trong diagnosis.json mô tả cờ ban đầu.

Nhật ký T1–T4 có 28/40 lượt mở. T6 không cộng vào ngân sách. Lo4 chưa ghi lượt xác minh T4 sau sửa và lo5 chưa có lượt mở T1–T4 trong nhật ký.
