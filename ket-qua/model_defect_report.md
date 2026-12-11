# Báo cáo lỗi model · BlueTeam · P3

Nhóm `024`, lớp K5-L2. Hồ sơ cập nhật đến commit `d1a040b` trên main; nguồn sửa P2 ban đầu a97386a. P3: Dương Quang Chung, MSSV 2A202603217. QC seed là chuỗi `024`, khớp TEAM và quyết định P4.

## 1. Tóm tắt và trạng thái cuối phần P3

Đã gộp 17 lượt P2 (gồm 3 lượt lo4 vừa bổ sung) và 11 lượt P3, tổng 28/40 lượt đã ghi, còn 12 theo audit_log hiện tại. Không có lượt soi mới trong lần hoàn thiện hồ sơ này. P3 đã kiểm lo3 ở vòng 2; kiểm chéo lo1/lo2 ở vòng 3; đọc báo cáo lo4 ở vòng 1. Không tự mở toàn bộ 6 lô.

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
| lo4 L-SIZE bản gốc | P2 báo Car median ratios=0.801/0.826/0.822; scale 1.2 giữ đáy; bản sau Car median≈4.25×1.78×1.53 m | P2 bổ sung 3 ca s04f27:p2, s03f52:p31, s02f06:p27 với tỷ lệ điểm trong box trước/sau 46→100%, 65→100%, 59→75%. P3 chưa xem CVAT lo4; chưa có 2 lượt T4 xác minh sau sửa khác box xác nhận |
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

- Tổng đã ghi 28/40: P2=17, P3=11. Lo1=9, lo2=5, lo3=5, lo4=3, lo5=0, lo6=6. T6 không tính vào ngân sách. Nếu có log ở máy khác phải gộp trước khi dùng 12 lượt còn lại.
- Dũng đã bổ sung 3 lượt lo4 và làm rõ s01f59:p21 (CVAT #58): số 58 là ID hiển thị, không phải p58 của frame. Hai điểm bàn giao P2 từng thiếu đã được xử lý; không còn yêu cầu Dũng bổ sung lại hai mục này.
- Đã có audit_plan của P1. Phân bổ thực tế lo1=9 vượt 7 theo kế hoạch; kế hoạch cũng nêu 6 lượt T1 thuộc 6 lô nhưng chưa có dòng T1 tương ứng trong audit_log. P1 cần xác minh liệu đó là lượt khác hay trùng lượt đã ghi, bổ sung frame/box/reviewer thật và ghi thay đổi kế hoạch; P3 không bịa nhật ký từ số tổng. Nếu cả 6 là lượt riêng chưa ghi thì tổng báo là 34/40, không phải 28, và còn 6 thay vì 12. Chưa cộng vào CSV khi thiếu định danh.
- fix_log lo1 giữ nguyên các tham số/before/after của P2, thêm 2 box P3 kiểm bản cuối vào rechecked. Chỉ số 0.213→0.042 m trong báo cáo này được tính lại theo rule, khác đại lượng dịch tối ưu ghi trước đó của P2.
- Hai E6 lo3 do P2 ghi cần P1 duyệt mức chinh; chưa kiểm E4/E5/E8 toàn frame, chưa xác nhận đầu–đuôi 2 Cyclist bằng camera. Không gọi L-NONE là chứng minh mọi box sạch.
- P4 đã đưa lên qc.csv 60 box, seed `024`, mỗi lô 9–13 box. Lệnh summary kiểm được định danh/hash/phạm vi; các mã E4/E6 suy từ xóa/thêm trên task QC vẫn cần xác nhận ngữ nghĩa. Không dùng việc đủ cấu trúc để tuyên bố mọi mã lỗi đã được chứng minh trực quan.
- Ba ticket: TK-1 E6 lo3 (nguồn P2, chưa tái kiểm); TK-2 L-XY lo1 đã sửa và kiểm lại P3; TK-3 E3 tham chiếu lo2. Không tuyên bố Coach đã tiếp nhận.

## 7. Truy xuất và kiểm lại phân tích AI

**Lưu ý định dạng cho P5:** TEAM và năm báo cáo cá nhân dùng MSSV thật dạng `2A202603...`. Bộ kiểm `labkit/git_gate.py` hiện dùng regex chỉ nhận chữ số cho bảng MSSV, tên báo cáo và danh sách tệp được thêm sau khóa; vì vậy hàm team_members từ chối cả năm mã hợp lệ của nhóm. P3 giữ đúng MSSV người dùng xác nhận và không sửa bộ kiểm tra để làm mất lỗi. Cần P5 báo Coach thống nhất bản kiểm hỗ trợ MSSV chữ-số trước khi chạy mốc lock/submit. Đã kiểm riêng có đúng năm MSSV không trùng và mỗi MSSV có một báo cáo; đây không phải khẳng định checkpoint lock/submit đã đạt.

Kiểm API xác nhận task39 giữ nhãn gốc lo1; tạo task45 riêng và nạp 220 cuboid từ lo1_fixed.json. Task40 giữ nguyên nhãn lo2. Đã đối chiếu số frame/shape, pp_id hoặc hình học; không ghi đè task gốc. Sidebar ID khác p<n>, phải tra đúng nguồn.

- SHA256 lo1_fixed.json: `9efb739cb2fd20393e4b9f9b138113802a80816073ef494958679e2c4144d4ca`
- SHA256 data/lo2/prelabel.json: `43b25e4b9e50e8e388ac5ba7838e89a84c971988518a9e3dbfd66fec3634f9f2`

Chạy lại `src/batch_checks.py data --fixed ket-qua` ra local/p3_current_final_report.json khớp báo cáo P2 về cờ cả lô. Số chi tiết trước/sau từng rule lưu local/p3_lo1_before_after.json và local/p3_lo2_before_after.json; không đưa dữ liệu ảnh/LiDAR lên fork. Các công cụ hỗ trợ AI đã được kiểm bằng đối chiếu nhãn số, API và view CVAT; người học cần đọc lại giới hạn trong báo cáo.

## 8. Đối chiếu QC và quyết định P4 mới nhất

P4 Hiếu đề xuất Release lo2/lo3/lo4, Hold lo1/lo5/lo6 trong decision.md và diagnosis.json. P3 giữ nguyên các phán quyết đó; việc sửa tốt lỗi gốc không đủ để bỏ qua nghi vấn model còn lại. Sau đây là số từ qc.csv, không phải lượt xem độc lập mới của P3.

| Lô | Mẫu | OK | E1 | E3 | E4 | E6 | E7 | Phán quyết P4 |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| lo1 | 9 | 2 | 0 | 0 | 1 | 6 | 0 | Hold |
| lo2 | 10 | 5 | 0 | 1 | 0 | 3 | 1 | Release |
| lo3 | 9 | 4 | 0 | 0 | 1 | 3 | 1 | Release |
| lo4 | 9 | 5 | 2 | 0 | 0 | 1 | 1 | Release |
| lo5 | 10 | 0 | 1 | 0 | 0 | 9 | 0 | Hold |
| lo6 | 13 | 2 | 1 | 0 | 0 | 10 | 0 | Hold |

P4 xác nhận 9 E6 ở lo5; các E6/E4 khác còn có trường hợp suy ra từ xóa ID hoặc thêm Cyclist gần Car bị xóa. Không tự coi một ID bị xóa là box ma hoặc hai nhãn gần nhau là thay class. Không gộp tỷ lệ này với cờ script trên toàn lô. Những sửa đổi ở job QC riêng chưa được áp vào JSON đầy đủ; chưa đổi final_file hoặc tạo bản sửa mới.

Đặc biệt lo1 s01f29:p1 từng được P3 kiểm phép dịch XY nhưng code để trống vì chưa xác minh class/box ma; P4 hiện ghi E6 từ thao tác xóa. Điều này bổ sung một nghi vấn khác, không chứng minh phép dịch XY sai. Giữ Hold hiện tại của P4 trong khi xác minh.

### Bảng lỗi được ghi trong QC theo class × khoảng cách × lô

Mỗi ô là k/n, k box có code khác OK trong qc.csv, n số box mẫu tương ứng trên đúng tệp cuối (r=sqrt(x²+y²), m). Đây là mã P4 đang ghi, có các ca suy đoán đã nêu; không phải tỷ lệ lỗi xác nhận toàn lô. Ô không có mẫu ghi “chưa lấy mẫu”. Class trong bảng là class ban đầu ở tệp cuối, trước sửa trên job QC.

| Lô | Class gốc | <15 m | 15–30 m | 30–50 m |
|---|---|---|---|---|
| lo1 | Car | 1/1 | 0/2 | 3/3 |
| lo1 | Cyclist | chưa lấy mẫu | 1/1 | 1/1 |
| lo1 | Pedestrian | 1/1 | chưa lấy mẫu | chưa lấy mẫu |
| lo2 | Car | 1/3 | chưa lấy mẫu | 1/2 |
| lo2 | Cyclist | 1/1 | 1/3 | chưa lấy mẫu |
| lo2 | Pedestrian | chưa lấy mẫu | chưa lấy mẫu | 1/1 |
| lo3 | Car | 0/1 | chưa lấy mẫu | 5/7 |
| lo3 | Cyclist | 0/1 | chưa lấy mẫu | chưa lấy mẫu |
| lo4 | Car | chưa lấy mẫu | 0/3 | 2/3 |
| lo4 | Cyclist | chưa lấy mẫu | chưa lấy mẫu | 1/2 |
| lo4 | Pedestrian | chưa lấy mẫu | chưa lấy mẫu | 1/1 |
| lo5 | Car | 1/1 | 2/2 | 3/3 |
| lo5 | Cyclist | chưa lấy mẫu | chưa lấy mẫu | 3/3 |
| lo5 | Pedestrian | chưa lấy mẫu | 1/1 | chưa lấy mẫu |
| lo6 | Car | 1/2 | 2/2 | 2/2 |
| lo6 | Cyclist | 1/1 | 2/3 | 2/2 |
| lo6 | Pedestrian | chưa lấy mẫu | 1/1 | chưa lấy mẫu |
