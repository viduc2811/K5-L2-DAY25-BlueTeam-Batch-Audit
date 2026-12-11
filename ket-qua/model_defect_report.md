# Báo cáo lỗi model · BlueTeam · P3

Nguồn bàn giao P2: commit `a97386a` trên main. QC seed người dùng chỉ định: chuỗi `024`. P2 ghi mã T024 trong script_note; tên nhóm/mã chính thức cần khớp TEAM khi P1 hoàn thiện.

## 1. Tóm tắt và trạng thái cuối phần P3

Đã gộp 14 lượt P2 với 7 lượt P3 trước pull và thêm 4 lượt P3 kiểm bản cuối, tổng 25/40, còn 15 lượt theo audit_log hiện tại. P3 đã kiểm lo3 ở vòng 2; kiểm chéo lo1/lo2 ở vòng 3; đọc báo cáo lo4 ở vòng 1. Không tự mở toàn bộ 6 lô.

P2 cảnh báo bản gốc lo1 L-XY, lo4 L-SIZE, lo6 L-Z, sửa tương ứng dịch XY, scale Car, dịch Z. P3 chạy lại code mới trên đúng tệp cuối: cả 6 lô không còn cờ hàng loạt, khớp batch_report_sau_sua.json. Điều này không chứng minh mọi box đều đúng. Mẫu xem P3 còn một số cờ kích thước ngoài khoảng tham chiếu; P2 đã ghi hai nghi vấn box ma ở lo3, dẫn nguồn riêng trong TK-1.

| Lô P3 xác minh | Phiên bản cuối | Kiểm CVAT mới | Kết quả và đề nghị cho P4 |
|---|---|---|---|
| lo1 | lo1_fixed.json, dx=-0.45 m, dy=+0.37 m | task/job45: s01f29:p1 và p2, khác các box P2 xác nhận/sửa | Đã mở 2 box mới sau sửa; script XY norm median 0.213→0.042 m, hết cờ; chưa thấy lệch XY cùng kiểu rõ ở view hiện tại. Đề nghị giữ phép sửa để đưa qua QC, không xác nhận mọi E đều OK |
| lo2 | prelabel gốc, không có phép sửa | task/job40: s01f05:p23 và p22, khác p10/p24 P3 đã xem và s01f44:p23 P2 đã xem | Không có cờ cả lô; p22 rộng 2.1494 m ngoài cận 2.1 m. Giữ nguyên để QC; không bịa lo2_fixed.json hoặc nhật ký sửa |

Mẫu kiểm không ngẫu nhiên và chỉ một frame mỗi lô trong lượt này. Release/Hold/Rework cuối thuộc P4/P1 dựa trên QC riêng T6; báo cáo này không thay diagnosis.json.

## 2. Cờ kích thước theo class × khoảng cách × lô

Mỗi ô là k/n: k box ngoài Bảng 4.3 trên n box nhãn đủ điều kiện. Đây là cảnh báo hình học tự động, KHÔNG phải k lỗi đã xác nhận. Khoảng cách ngang r: <15; 15≤r<30; 30≤r≤50 m. Không có nhãn trong ô ghi không có box.

| Lô | Class | <15 m | 15–30 m | 30–50 m | Nguồn số |
|---|---|---|---|---|---|
| lo1 | Car | 12/29 | 24/55 | 24/57 | data/lo1/prelabel.json; P3_SO-LIEU-TU-DONG.md |
| lo1 | Cyclist | 0/9 | 4/35 | 1/25 | data/lo1/prelabel.json; P3_SO-LIEU-TU-DONG.md |
| lo1 | Pedestrian | 0/1 | 2/3 | 1/5 | data/lo1/prelabel.json; P3_SO-LIEU-TU-DONG.md |
| lo2 | Car | 12/17 | 11/17 | 7/27 | data/lo2/prelabel.json; P3_SO-LIEU-TU-DONG.md |
| lo2 | Truck | 0/3 | 0/3 | 0/2 | data/lo2/prelabel.json; P3_SO-LIEU-TU-DONG.md |
| lo2 | Bus | không có box | không có box | 1/2 | data/lo2/prelabel.json; P3_SO-LIEU-TU-DONG.md |
| lo2 | Cyclist | 0/3 | 8/16 | 6/11 | data/lo2/prelabel.json; P3_SO-LIEU-TU-DONG.md |
| lo2 | Pedestrian | 0/3 | 0/5 | 0/5 | data/lo2/prelabel.json; P3_SO-LIEU-TU-DONG.md |
| lo3 | Car | 15/31 | 20/43 | 19/64 | data/lo3/prelabel.json; P3_SO-LIEU-TU-DONG.md |
| lo3 | Cyclist | 0/9 | 0/15 | 1/14 | data/lo3/prelabel.json; P3_SO-LIEU-TU-DONG.md |
| lo3 | Pedestrian | không có box | 1/3 | 1/4 | data/lo3/prelabel.json; P3_SO-LIEU-TU-DONG.md |
| lo4 | Car | 28/28 | 51/51 | 56/56 | data/lo4/prelabel.json; P3_SO-LIEU-TU-DONG.md |
| lo4 | Cyclist | 0/4 | 0/16 | 1/10 | data/lo4/prelabel.json; P3_SO-LIEU-TU-DONG.md |
| lo4 | Pedestrian | không có box | 1/2 | 1/3 | data/lo4/prelabel.json; P3_SO-LIEU-TU-DONG.md |
| lo5 | Car | 10/29 | 14/36 | 14/58 | data/lo5/prelabel.json; P3_SO-LIEU-TU-DONG.md |
| lo5 | Cyclist | 0/4 | 1/24 | 2/21 | data/lo5/prelabel.json; P3_SO-LIEU-TU-DONG.md |
| lo5 | Pedestrian | 2/2 | 5/6 | 1/2 | data/lo5/prelabel.json; P3_SO-LIEU-TU-DONG.md |
| lo6 | Car | 17/32 | 22/51 | 21/45 | data/lo6/prelabel.json; P3_SO-LIEU-TU-DONG.md |
| lo6 | Cyclist | 0/9 | 2/31 | 0/19 | data/lo6/prelabel.json; P3_SO-LIEU-TU-DONG.md |
| lo6 | Pedestrian | không có box | 3/3 | 0/2 | data/lo6/prelabel.json; P3_SO-LIEU-TU-DONG.md |

## 3. Nguyên nhân gốc và giới hạn chứng cứ

| Phạm vi | Bằng chứng hiện có | Nhận định |
|---|---|---|
| lo1 L-XY bản gốc | P2 mở 3 box thấy lệch khoảng 0.57 m; sửa dx=-0.45, dy=+0.37; chỉ số XY trung vị P3 tính lại 0.213→0.042 m | Phép sửa có cơ sở; nghi quy trình chuyển vị trí/hệ tọa độ hoặc model. Chưa truy vết pipeline nên chưa khẳng định nguyên nhân gốc |
| lo4 L-SIZE bản gốc | P2 báo Car median ratios=0.801/0.826/0.822; scale 1.2 giữ đáy; bản sau Car median≈4.25×1.78×1.53 m | Số liệu và phép sửa do P2 bàn giao; P3 chưa xem CVAT lo4. Cần người giữ lo4 bổ sung xác minh trước/sau |
| lo6 L-Z bản gốc | P2 xác nhận 3 box; median đáy−đất=0.535 m, sau dz=-0.43 còn 0.105 m theo fix_log | Do P2 xác nhận; P3 chỉ chạy lại script, không nhận là kiểm mắt riêng |
| lo3 E6 nghi vấn | P2 nêu 2 frame/box và camera trong audit_log | Hai ca lẻ, không làm bằng chứng lỗi cả lô. Nguyên nhân model là giả thuyết, chưa chứng minh |
| Các box E3 tham chiếu | Số cạnh ngoài Bảng 4.3 ở vài box của lo1/lo2/lo3 | Có thể là sai số model hoặc giới hạn khoảng tham chiếu; chưa đo vật thật nên không scale cả lô từ các ca này |

## 4. So với Day 24

Đã tìm được repo cùng nhóm `K5-L2-Day24-BlueTeam-CuboidChain` trên máy. Dùng snapshot chính thức `ket-qua/snapshots/r1_L2_T.csv` để đối chiếu nhãn; không dùng bộ practice-L2 tự chọn thay hồ sơ nhóm.

| Điểm yếu/giới hạn Day24 | Nguồn và số liệu | Đối chiếu Day25 |
|---|---|---|
| Kích thước Car ngoài khoảng tham chiếu | Snapshot r1_L2_T: 16/64 Car trong 50 m ngoài ít nhất một khoảng Bảng 4.3 khi tính lại bằng đúng khoảng Day25; đây là cờ hình học, chưa phải lỗi người gán đã được audit xác nhận | Trong mẫu P3: một Car lo3, một Car lo1 và một Car lo2 ngoài bảng; lo4 có 135/135 Car ngoài bảng theo thống kê toàn lô, cần người giữ lô xác minh. Không suy ra tỷ lệ lỗi thật hoặc cùng nguyên nhân |
| Giới hạn kiểm hướng đầu–đuôi | script_report.md Day24: R_AXIS đo trục modulo 180°, vì vậy lật 180° có thể không được bắt; báo cáo nói chưa có precision/recall thực tế | Mẫu P3 hiện chưa xác nhận được đầu–đuôi của Cyclist lo1/lo3 bằng camera; không coi kích thước trong bảng hoặc không có cờ là nhãn đúng. Cần ít nhất 2 kiểm camera phù hợp trước kết luận L-YAW |

Nguồn Day24 là hồ sơ nhãn và báo cáo kỹ thuật, chưa có audit kiểm chéo đầy đủ. Vì vậy hai dòng trên mô tả rủi ro/giới hạn được ghi nhận, không tuyên bố có hai loại lỗi đã được Coach xác nhận. Nếu rubric yêu cầu hai lỗi thực tế đã xác nhận của Day24, còn cần nhật ký audit của nhóm.

## 5. Nhật ký kiểm CVAT và phiên bản

AI thao tác thay vai P3 theo yêu cầu; chưa có lượt kiểm độc lập của người học. Giữ đủ 7 lượt cũ, không xóa lịch sử kiểm bản gốc. Bổ sung 4 dòng dữ liệu 22–25 trong audit_log (dòng tệp 23–26).

| Dòng dữ liệu | Lô/frame/box | Task / sidebar / server shape | Bằng chứng |
|---:|---|---|---|
| 22 | lo1 s01f29:p1 | 45 / 1 / 4745; pp_id=252 | DETAILS=1.98/0.58/1.72 m; Top/Side/Front và camera frame; số điểm trong box 61→113 |
| 23 | lo1 s01f29:p2 | 45 / 2 / 4746; pp_id=122 | DETAILS=4.48/1.71/1.47 m; Top/Side/Front và camera frame; số điểm 547→965 |
| 24 | lo2 s01f05:p23 | 40 / 3 / 3895; pp_id trống | DETAILS=4.39/2.04/1.64 m trong bảng; không kết luận đầy đủ class/yaw/E7 từ view một mặt |
| 25 | lo2 s01f05:p22 | 40 / 4 / 3894; pp_id trống | DETAILS=4.31/2.15/1.93 m; E3 tham chiếu vì W=2.1494>2.1 m |

Không tự ghi OK toàn diện cho box chỉ vì không có cờ. Hai box lo1 mới có fixed=Y để nhận diện bản có biến đổi P2; code để trống vì phạm vi xác minh là phép sửa XY, không tất cả mã E. Tâm trung bình điểm bị lệch về bề mặt nhìn thấy, không dùng nó làm ground truth tâm xe.

Kiểm số trên p2 lo1 cho thấy số điểm tăng nhưng độ lệch tâm điểm đơn box tăng 1.010→1.205 m; đây là giới hạn do bề mặt quan sát/điểm được thu thêm, không che giấu chỉ số bất lợi. Ở cấp lô, norm của vector trung vị giảm; mẫu/điểm trong box cũng thay đổi theo phép dịch, nên cần QC trên vật thể thật để nghiệm thu.

## 6. Ngân sách, bàn giao và phần chưa kiểm

- Tổng 25/40: P2=14, P3=11. Lo1=9, lo2=5, lo3=5, lo6=6; lo4/lo5 chưa có lượt trong log gộp. Nếu còn log trên máy khác, gộp trước khi dùng 15 lượt còn lại.
- Có thể P2 đã xem lo4 nhưng chưa ghi trong audit_log (fix_log nêu mở xác nhận mà không có dòng tương ứng). P2 cần bổ sung các lượt thực sự đã mở, không suy ra số lượt hoặc reviewer; 25 chưa phải bảo đảm tổng thực tế toàn nhóm.
- Chưa có audit_plan đã khóa trong repo. P1 cần so ngân sách từng lô và ghi thay đổi kế hoạch nếu cần.
- fix_log lo1 đã thêm 2 box P3 xác minh mới và chỉ số trước/sau. Giữ nguyên các phép sửa P2. Giữ nguyên reason/before/after của P2; tham chiếu s01f59:p58 trong reason cần P2 đối chiếu vì p58 không có trong frame nguồn, trong khi audit P2 ghi p21. Chỉ bổ sung bằng chứng P3 vào rechecked; số chạy lại trước/sau ghi trong báo cáo này.
- Hai E6 lo3 do P2 ghi cần P1 duyệt mức chinh; chưa kiểm E4/E5/E8 toàn frame, chưa xác nhận đầu–đuôi 2 Cyclist bằng camera. Không gọi L-NONE là chứng minh mọi box sạch.
- Chưa làm QC T6 (60 box, ≥8 mỗi lô). P4 dùng seed `024`, rút từ đúng tệp cuối. Không dùng 25 lượt điều tra thay QC.
- Ba ticket: TK-1 E6 lo3 (nguồn P2, chưa tái kiểm); TK-2 L-XY lo1 đã sửa và kiểm lại P3; TK-3 E3 tham chiếu lo2. Không tuyên bố Coach đã tiếp nhận.

## 7. Truy xuất và kiểm lại phân tích AI

Kiểm API xác nhận task39 giữ nhãn gốc lo1; tạo task45 riêng và nạp 220 cuboid từ lo1_fixed.json. Task40 giữ nguyên nhãn lo2. Đã đối chiếu số frame/shape, pp_id hoặc hình học; không ghi đè task gốc. Sidebar ID khác p<n>, phải tra đúng nguồn.

- SHA256 lo1_fixed.json: `9efb739cb2fd20393e4b9f9b138113802a80816073ef494958679e2c4144d4ca`
- SHA256 data/lo2/prelabel.json: `43b25e4b9e50e8e388ac5ba7838e89a84c971988518a9e3dbfd66fec3634f9f2`

Chạy lại `src/batch_checks.py data --fixed ket-qua` ra local/p3_current_final_report.json khớp báo cáo P2 về cờ cả lô. Số chi tiết trước/sau từng rule lưu local/p3_lo1_before_after.json và local/p3_lo2_before_after.json; không đưa dữ liệu ảnh/LiDAR lên fork. Các công cụ hỗ trợ AI đã được kiểm bằng đối chiếu nhãn số, API và view CVAT; người học cần đọc lại giới hạn trong báo cáo.
