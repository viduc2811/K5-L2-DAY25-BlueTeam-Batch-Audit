# Báo cáo cá nhân Day 25 · Nguyễn Hoàn Thiện

- **MSSV:** `2A202603123` · **Lớp:** `K5-L2` · **Nhóm:** `024` · **Vai trò:** `P5`
- **Phần việc phụ trách:** Nhắc giờ theo các mốc `15:00` (`audit_plan.md`), `17:25` (`lock-d25`) và `submit-d25`; điều phối đổi vòng T4 theo lịch 5 người (`lo6` vòng 1 → `lo5` vòng 2 → `lo4` vòng 3); rà soát tên tệp, cấu trúc `ket-qua/` & `report/team/` theo [SUBMISSION.md](../../SUBMISSION.md) và phối hợp đối chiếu số liệu QC `60` box cùng `P4`.

## Phiếu cá nhân

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu (`s01f00`) | Pre-label tiết kiệm công (`89,5%` trên phần đã sửa 4 box, công sửa `2,0`), nhưng các box Car điểm tin cậy `0,863–0,876` vẫn có thể lệch tâm `0,45–0,87 m`. | Sau khi dịch 4 box `pp_id` 6–9 trên job CVAT 49, `checks.py` giảm từ `11` xuống `7` cờ; đối chiếu v1 còn 4 ứng viên thiếu box (`5724–5727`). | Kiểm camera để xác minh 4 ứng viên thiếu box và giữ nguyên quy tắc không tự suy đoán nếu chưa thấy trên ảnh. |
| Lô của tôi ở vòng 1 (`lo6`) | Xác nhận `lo6` bị lỗi cả lô `L-Z` (nâng đáy đồng loạt). | Trung vị `z - h/2 - ground_z = +0,535 m` trên `178` box đo được (`76%` lệch > `0,30 m`); trên CVAT thấy bánh và cản xe bị cắt khỏi đáy box (`s01f43:p19` lệch `0,53 m`, `s01f56:p7` lệch `0,61 m`, `s02f34:p29` lệch `0,71 m`). | Theo dõi vòng 2/3 sau khi P2 chạy `fix_lot.py --dz -0.43` để xác nhận trung vị giảm về `0,105 m`. |
| Lô của tôi ở vòng 2 (`lo5`) | `lo5` không bị cờ script hàng loạt (`L-NONE`), nhưng khi kiểm QC phát hiện tỷ lệ box thừa/nghi `E6` rất cao (`9/10` box trong mẫu) cùng `1` Car ngược hướng. | Trên 4 frame kiểm QC (`Job 29`), `P4` ghi nhận `9` box thừa và Car `s05f19:p25` lệch yaw `179,0°`. Tỷ lệ xóa cao tương tự `lo1` (`6/9`) và `lo6` (`10/13`). | Đề nghị giữ **Hold** `lo5` cùng `lo1`, `lo6` để phân biệt lỗi model chung hay lỗi riêng của lô trước khi giao. |
| Lô của tôi ở vòng 3 (`lo4`) | Giữ phép sửa `L-SIZE` tăng `20%` ba chiều Car (`--scale-l/w/h 1.2 --keep-base`); sau sửa `lo4` đạt chuẩn để **Release**. | Trước sửa: `0%` Car (`0/135`) nằm trong Bảng 4.3, trung vị tỷ lệ `l/w/h` là `0,80 / 0,83 / 0,82`. Sau sửa: tăng lên `74%` trong Bảng 4.3, điểm xe trong box tăng từ `31%` lên `94%`, mẫu QC `9` box không có mã lỗi nào vượt `30%`. | Đảm bảo nhật ký `audit_log.csv` và `fix_log.csv` khớp đầy đủ bằng chứng cho `lo4_fixed.json`. |
| Một cảnh báo của script mà tôi cho là nhầm | Cảnh báo `L-Z` ban đầu khi so trung vị đáy từng class với `REF_BASE` làm `lo1`, `lo3`, `lo4` bị báo oan (`script_note.md`). | `Cyclist`/`Pedestrian` ít box và lệch theo đặc trưng class chứ không phải nâng đáy cả lô; khi đổi sang đo `ground_z` tại chỗ thì chỉ còn `lo6` bị cờ `L-Z`. | Giữ công thức đo theo `ctx.ground_z` tại chỗ trong `batch_checks.py`. |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | Car `s05f19:p25` ở `lo5` và Car `s01f00:pp_id=7` ở T1: nhìn sơ khung hộp khớp cụm điểm nên định giữ, nhưng kiểm kỹ góc nhìn camera/LiDAR phải xoay/dịch lại. | `s05f19:p25` bị ngược đầu `179,0°` (`E1`), còn `pp_id=7` lệch `0,348 m` so với trung điểm cụm điểm và giảm còn `0,069 m` sau khi dịch tâm. | Luôn đối chiếu ảnh camera ở các ca đỗ xe để không bỏ sót lỗi `E1` ngược đầu. |

**Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu:** Trước khi tổng hợp QC cả 6 lô, tôi dự kiến chỉ `lo6`, `lo4`, `lo1` có vấn đề vì có cờ `L-*` từ script; tuy nhiên sau khi đối chiếu `60` box mẫu trong [qc.csv](../../ket-qua/qc.csv) và [decision.md](../../ket-qua/decision.md), tỷ lệ box thừa nghi `E6` ở `lo5` (`9/10`), `lo6` (`10/13`) và `lo1` (`6/9`) đều rất cao, nên nhóm thống nhất **Release** `lo2, lo3, lo4` và **Hold** `lo1, lo5, lo6` (`root_cause = model`) để tránh kết luận nhầm lỗi riêng từng lô trước khi đối chiếu với đáp án của Coach ở T7.

## Exit ticket

1. **Lỗi cả lô khác lỗi một box thế nào?**
   Lỗi cả lô lặp lại theo cùng một quy luật có hệ thống trên đa số box của một batch, còn lỗi một box chỉ xảy ra đơn lẻ ở từng vật thể. Ví dụ mã **`L-Z`** ở **`lo6`**: trên `178` box đo được mặt đất, trung vị độ lệch đáy `z - h/2 - ground_z` là **`+0,535 m`** và **`76%`** số box lệch cùng chiều vượt quá `0,30 m` (so với các lô sạch chỉ `0,05–0,11 m`).
2. **Sau một phép sửa, bằng chứng nào để giữ hay hoàn tác?**
   Phải đo lại **cùng một chỉ số** trên toàn lô trước và sau khi sửa, kết hợp mở kiểm tra ít nhất 2 box mới ở lượt tiếp theo. Ví dụ ở **`lo4` (`L-SIZE`)**: sau khi chạy `--scale-l --scale-w --scale-h 1.2 --keep-base`, tỷ lệ Car đạt Bảng 4.3 tăng từ **`0%` lên `74%`** (`135` Car) và tỷ lệ điểm LiDAR nằm trong box tăng từ **`31%` lên `94%`**, nên **giữ** phép sửa; nếu chỉ số tệ đi hoặc làm hỏng các chiều/đáy thì **hoàn tác** ngay.
3. **Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu?**
   Nhóm kiểm tra toàn bộ cả `7` box đó (không đủ `10` box tối thiểu theo quy định), chọn quyết định **`Hold`**, giữ trạng thái `Hold` đến lúc nộp và ghi rõ lý do thiếu mẫu vào trường **`qc_shortfall`** trong **`ket-qua/diagnosis.json`** (đồng thời ghi nhận số lượng thực tế và quyết định vào `ket-qua/decision.md`).
