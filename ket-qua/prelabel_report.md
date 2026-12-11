# Pre-label có tiết kiệm công không · Nhóm 024

Frame đang dùng cho T1 là `s01f00`, thuộc L1 của Day 24. Bản v1 lấy từ `r2_L1_K2.csv` và lưu ở `local/day24_v1.csv`. Nhóm cần đối chiếu lựa chọn frame và bản v1 với chỉ định của Coach trước khi khóa bài.

Đã rà 10 box đầu (`pp_id` 0–9) và lưu bốn phép dịch tâm XY vào job CVAT 49. Giữ sáu box còn lại trong mẫu. Bản `local/t1_final.csv` ghi lại các tọa độ đã lưu để chạy cả ba phép `prelabel.py cost` trên `s01f00`.

| So sánh | Giữ nguyên | Sửa | Xóa | Thêm | Công sửa (0,3·xóa + 1·thêm + 0,5·sửa) |
|---|---:|---:|---:|---:|---:|
| pre-label → bản đã sửa | 15 | 4 | 0 | 0 | 2,0 |
| pre-label → Day 24 v1 | 11 | 8 | 0 | 4 | 8,0 |
| bản đã sửa → Day 24 v1 | 14 | 5 | 0 | 4 | 6,5 |

Trong phạm vi đã sửa, bốn lần dịch box tốn 2,0 điểm công. Theo công thức của bài, vẽ mới 19 box trong bản đang lưu tốn 19 điểm, tương ứng mức tiết kiệm ước tính 89,5%. Khi lấy đầy đủ 23 box của v1 làm đích, chi phí chỉnh từ pre-label là 8,0 điểm và phần còn lại sau lượt sửa là 6,5 điểm. Đây là điểm công theo công thức, không phải thời gian bấm đồng hồ.

## Sửa tâm box và kiểm tra lại

Tôi lấy trung điểm giữa phân vị 5 và 95 của các điểm LiDAR trong box theo hai trục ngang, sau khi bỏ các điểm trong 0,20 m gần đáy. Bản v1 dùng để tính chi phí đối chiếu. Các phép dịch giữ nguyên độ cao, kích thước, yaw và class.

| `pp_id` | Δx (m) | Δy (m) | Lệch lớn nhất theo hai trục trước (m) | Sau (m) |
| --- | ---: | ---: | ---: | ---: |
| 6 | −0,738 | +0,026 | 0,738 | 0,000 |
| 7 | −0,071 | +0,348 | 0,348 | 0,069 |
| 8 | −0,013 | −0,866 | 0,866 | 0,037 |
| 9 | −0,111 | −0,602 | 0,608 | 0,037 |

`checks.py` giảm từ 11 xuống 7 cờ trên 19 box. Mã E7 ở `pp_id=6` là ví dụ script phát hiện lệch tâm. Đối chiếu với v1 cho thấy bốn ứng viên thiếu box mà script chạy trên pre-label không báo: `5724` và `5725` (Pedestrian), `5726` (Cyclist) và `5727` (Bus). Bốn vùng có lần lượt 49, 67, 428 và 592 điểm LiDAR sau khi bỏ phần gần đáy. Cần xác minh class và độ che khuất bằng camera trước khi thêm nhãn.

## 3 box tôi tin

| Frame | box_id | Class | pp_score | Vì sao tin |
|---|---|---|---|---|
| `s01f00` | `p1` (`pp_id=0`) | Car | 0,941 | BEV IoU 1,000 và trùng tâm với v1. |
| `s01f00` | `p2` (`pp_id=1`) | Car | 0,926 | BEV IoU 1,000 và trùng tâm với v1. |
| `s01f00` | `p3` (`pp_id=2`) | Car | 0,919 | BEV IoU 1,000 và trùng tâm với v1. |

## 3 box tôi không tin

| Frame | box_id | Class | pp_score | Vì sao không tin |
|---|---|---|---|---|
| `s01f00` | `p7` (`pp_id=6`) | Car | 0,876 | Có cờ E7 và lệch tâm 0,554 m so với v1. |
| `s01f00` | `p9` (`pp_id=8`) | Car | 0,867 | Có cờ E7 và lệch tâm 0,650 m so với v1. |
| `s01f00` | `p10` (`pp_id=9`) | Car | 0,863 | Có cờ E7 và lệch tâm 0,459 m so với v1. |

Trong frame này, tôi ưu tiên giữ các box Car có điểm tin cậy cao và lệch tâm LiDAR thấp. Ba ví dụ trên trùng với nhãn v1, nhưng các box Car có điểm tin cậy trên 0,86 vẫn có thể lệch tâm hơn 0,45 m so với v1.
