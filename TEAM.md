# TEAM · Day 25

- Mã nhóm: 024
- Lớp: K5-L2

Mỗi người có một mã vai `P1` … `P5`; dùng đúng mã này trong mọi nhật ký. T4 có 3 vòng, sau mỗi vòng lô chuyển sang người kế tiếp, nên mỗi lô qua 3 người. `lo1` … `lo6` trong bảng là 6 lô; số lô trong ô là lô bạn phụ trách ở vòng đó.

## Thành viên

Mỗi người một dòng. Giữ nguyên cột MSSV vì `labkit` đối chiếu cột này với tên tệp báo cáo cá nhân.

| MSSV | Họ và tên | Mã vai | Phần việc |
| --- | --- | --- | --- |
| 2A202603051 | Vi Thanh Đức | P1 | Kế hoạch kiểm định, mã lỗi, tiêu chí kết luận. Giữ task `lo1` và `lo2`. |
| 2A202603061 | Phạm Tiến Dũng | P2 | Viết `batch_checks.py` (quy tắc đo cả lô) và `fix_lot.py`, sửa lo1, lo4, lo6, mở box xác nhận và xác minh, ghi nhật ký của P2. |
| 2A202603217 | Dương Quang Chung | P3 | Tổng hợp audit/fix log và ngân sách, báo cáo lỗi model và 3 ticket; đọc lo4, kiểm lo3, xác minh lo1/lo2 theo vòng; báo cáo cá nhân và exit ticket. |
| 2A202603091 | Nguyễn Minh Hiếu | P4 | Rút và chia mẫu QC, đối chiếu 60 box trên CVAT, tổng hợp quyết định cho 6 lô. |
| 2A202603123 | Nguyễn Hoàn Thiện | P5 | Nhắc giờ các mốc nộp, điều phối đổi vòng T4, kiểm tra tên tệp, tổng hợp hồ sơ nộp và hỗ trợ QC/slide. |

## Chia vòng

**Nhóm 3 người**

| Vòng | P1 | P2 | P3 |
| --- | --- | --- | --- |
| 1 · Đọc báo cáo script | lo1, lo2 | lo3, lo4 | lo5, lo6 |
| 2 · Mở box và sửa | lo5, lo6 | lo1, lo2 | lo3, lo4 |
| 3 · Xác minh sau sửa | lo3, lo4 | lo5, lo6 | lo1, lo2 |

**Nhóm 4 người**

| Vòng | P1 | P2 | P3 | P4 |
| --- | --- | --- | --- | --- |
| 1 · Đọc báo cáo script | lo1, lo2 | lo3, lo4 | lo5 | lo6 |
| 2 · Mở box và sửa | lo6 | lo1, lo2 | lo3, lo4 | lo5 |
| 3 · Xác minh sau sửa | lo5 | lo6 | lo1, lo2 | lo3, lo4 |

**Nhóm 5 người**

| Vòng | P1 | P2 | P3 | P4 | P5 |
| --- | --- | --- | --- | --- | --- |
| 1 · Đọc báo cáo script | lo1, lo2 | lo3 | lo4 | lo5 | lo6 |
| 2 · Mở box và sửa | lo6 | lo1, lo2 | lo3 | lo4 | lo5 |
| 3 · Xác minh sau sửa | lo5 | lo6 | lo1, lo2 | lo3 | lo4 |

| Vai trò | Thành viên |
| --- | --- |
| Phụ trách hướng dẫn: kế hoạch, mã lỗi, luật quyết định, nguyên nhân gốc | P1 |
| Phụ trách script: `batch_checks.py`, `fix_lot.py` | P2 |
| Phụ trách nhật ký: nhật ký mở box và sửa, ngân sách, báo cáo lỗi model, phiếu lỗi | P3 |
| Phụ trách QC: QC ≥ 60 box, `qc.csv`, `decision.md`, `diagnosis.json` | P4 |
| Thành viên thứ 5: nhắc giờ, đổi vòng, tên tệp, slide | P5 |

Làm lô nào thì ngồi máy giữ task của lô đó; máy chung giữ đủ 6 lô (xem [RULES](RULES.md)). Mỗi người ghi một quyết định mình đã đổi sau khi mở box, đưa vào slide 4.
