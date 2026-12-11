# Thống kê nhãn tự động cho P3

Nguồn: thống kê prelabel gốc trước khi P2 sửa; chỉ box trong bán kính ngang 50 m. Đây là bảng nền lịch sử, không phải thống kê tệp cuối hoặc phán quyết Release/Hold/Rework. Kết quả CVAT/bản cuối mới nhất xem model_defect_report.md.

Cờ kích thước: ít nhất một cạnh ngoài Bảng 4.3, chưa phải lỗi E3 đã xác nhận. Đối chiếu Day24 đã được bổ sung riêng trong model_defect_report.md. Không tự suy ra nguyên nhân gốc.

| Lô | Class | Khoảng cách (m) | n | Cờ kích thước/n | Trung vị đáy (m) | Trung vị dài/rộng/cao (m) |
|---|---|---|---:|---|---:|---|
| lo1 | Car | 0-15 | 29 | 12/29 | -1.618 | 4.194/1.735/1.460 |
| lo1 | Car | 15-30 | 55 | 24/55 | -1.651 | 4.034/1.722/1.486 |
| lo1 | Car | 30-50 | 57 | 24/57 | -1.563 | 4.003/1.734/1.509 |
| lo1 | Cyclist | 0-15 | 9 | 0/9 | -1.183 | 1.894/0.704/1.735 |
| lo1 | Cyclist | 15-30 | 35 | 4/35 | -1.041 | 1.862/0.695/1.753 |
| lo1 | Cyclist | 30-50 | 25 | 1/25 | -1.405 | 1.896/0.664/1.760 |
| lo1 | Pedestrian | 0-15 | 1 | 0/1 | -1.728 | 0.898/0.815/1.648 |
| lo1 | Pedestrian | 15-30 | 3 | 2/3 | -0.959 | 0.957/0.839/1.727 |
| lo1 | Pedestrian | 30-50 | 5 | 1/5 | -1.140 | 0.841/0.780/1.724 |
| lo2 | Car | 0-15 | 17 | 12/17 | -1.740 | 4.393/1.799/1.442 |
| lo2 | Car | 15-30 | 17 | 11/17 | -1.762 | 4.386/1.904/1.581 |
| lo2 | Car | 30-50 | 27 | 7/27 | -1.823 | 4.364/1.818/1.567 |
| lo2 | Truck | 0-15 | 3 | 0/3 | -1.812 | 4.349/1.896/1.548 |
| lo2 | Truck | 15-30 | 3 | 0/3 | -1.011 | 5.691/2.396/2.769 |
| lo2 | Truck | 30-50 | 2 | 0/2 | -1.205 | 6.343/2.185/2.310 |
| lo2 | Bus | 30-50 | 2 | 1/2 | -1.399 | 9.356/2.934/3.039 |
| lo2 | Cyclist | 0-15 | 3 | 0/3 | -1.260 | 1.677/0.683/1.505 |
| lo2 | Cyclist | 15-30 | 16 | 8/16 | -1.321 | 1.910/0.781/1.453 |
| lo2 | Cyclist | 30-50 | 11 | 6/11 | -1.749 | 2.188/0.797/1.444 |
| lo2 | Pedestrian | 0-15 | 3 | 0/3 | -1.230 | 0.767/0.640/1.678 |
| lo2 | Pedestrian | 15-30 | 5 | 0/5 | -1.578 | 0.619/0.777/1.665 |
| lo2 | Pedestrian | 30-50 | 5 | 0/5 | -1.407 | 0.748/0.686/1.626 |
| lo3 | Car | 0-15 | 31 | 15/31 | -1.715 | 4.197/1.738/1.472 |
| lo3 | Car | 15-30 | 43 | 20/43 | -1.688 | 4.034/1.725/1.488 |
| lo3 | Car | 30-50 | 64 | 19/64 | -1.836 | 3.992/1.740/1.521 |
| lo3 | Cyclist | 0-15 | 9 | 0/9 | -1.695 | 1.980/0.717/1.756 |
| lo3 | Cyclist | 15-30 | 15 | 0/15 | -1.161 | 1.876/0.657/1.734 |
| lo3 | Cyclist | 30-50 | 14 | 1/14 | -1.867 | 1.884/0.720/1.754 |
| lo3 | Pedestrian | 15-30 | 3 | 1/3 | -1.489 | 0.840/0.724/1.757 |
| lo3 | Pedestrian | 30-50 | 4 | 1/4 | -1.823 | 0.886/0.781/1.787 |
| lo4 | Car | 0-15 | 28 | 28/28 | -1.644 | 3.544/1.467/1.241 |
| lo4 | Car | 15-30 | 51 | 51/51 | -1.699 | 3.527/1.480/1.265 |
| lo4 | Car | 30-50 | 56 | 56/56 | -1.713 | 3.541/1.494/1.298 |
| lo4 | Cyclist | 0-15 | 4 | 0/4 | -1.268 | 1.823/0.694/1.752 |
| lo4 | Cyclist | 15-30 | 16 | 0/16 | -1.061 | 1.914/0.686/1.780 |
| lo4 | Cyclist | 30-50 | 10 | 1/10 | -1.804 | 1.905/0.627/1.741 |
| lo4 | Pedestrian | 15-30 | 2 | 1/2 | -1.324 | 0.775/0.731/1.752 |
| lo4 | Pedestrian | 30-50 | 3 | 1/3 | -1.765 | 0.841/0.757/1.708 |
| lo5 | Car | 0-15 | 29 | 10/29 | -1.643 | 4.338/1.740/1.474 |
| lo5 | Car | 15-30 | 36 | 14/36 | -1.618 | 4.071/1.734/1.484 |
| lo5 | Car | 30-50 | 58 | 14/58 | -1.494 | 4.079/1.753/1.541 |
| lo5 | Cyclist | 0-15 | 4 | 0/4 | -1.250 | 1.913/0.716/1.767 |
| lo5 | Cyclist | 15-30 | 24 | 1/24 | -1.381 | 1.862/0.680/1.750 |
| lo5 | Cyclist | 30-50 | 21 | 2/21 | -1.748 | 1.890/0.709/1.777 |
| lo5 | Pedestrian | 0-15 | 2 | 2/2 | -1.176 | 1.067/0.715/1.785 |
| lo5 | Pedestrian | 15-30 | 6 | 5/6 | -1.329 | 0.954/0.717/1.736 |
| lo5 | Pedestrian | 30-50 | 2 | 1/2 | -1.444 | 1.148/0.753/1.745 |
| lo6 | Car | 0-15 | 32 | 17/32 | -1.195 | 4.124/1.718/1.482 |
| lo6 | Car | 15-30 | 51 | 22/51 | -1.230 | 3.955/1.722/1.476 |
| lo6 | Car | 30-50 | 45 | 21/45 | -1.317 | 3.924/1.722/1.529 |
| lo6 | Cyclist | 0-15 | 9 | 0/9 | -0.811 | 1.857/0.722/1.716 |
| lo6 | Cyclist | 15-30 | 31 | 2/31 | -0.568 | 1.862/0.678/1.751 |
| lo6 | Cyclist | 30-50 | 19 | 0/19 | -1.263 | 1.914/0.613/1.759 |
| lo6 | Pedestrian | 15-30 | 3 | 3/3 | -0.852 | 0.999/0.772/1.662 |
| lo6 | Pedestrian | 30-50 | 2 | 0/2 | -0.908 | 0.769/0.767/1.747 |

## Truy xuất nguồn

Cách tính: khoảng cách = sqrt(x²+y²); đáy = z-height/2; trung vị theo class và khoảng cách. Mỗi box chỉ đếm một lần trong mỗi ô. Đây là toàn bộ nhãn đủ điều kiện, không phải mẫu xem tay.

- `data/lo1/prelabel.json`: SHA256 `2a14ca44bcce9710c139cb52ca71532448c592379e622dbd2a441d68f99809bc`
- `data/lo2/prelabel.json`: SHA256 `43b25e4b9e50e8e388ac5ba7838e89a84c971988518a9e3dbfd66fec3634f9f2`
- `data/lo3/prelabel.json`: SHA256 `7e32b4cd59255986aaadb7aab004e2abf9e34ad2a179e2c6727eef50eaec57c7`
- `data/lo4/prelabel.json`: SHA256 `72fe39f42ba3a35270000db354af63bbe1ffaa2e10d6fb8f12c6d736962bf921`
- `data/lo5/prelabel.json`: SHA256 `971766dc405215e9079185c62c2e1f3c1bd560b61df854c207b2e4431893e5f2`
- `data/lo6/prelabel.json`: SHA256 `d6fad5f9c3fda093d0ee7e3ba692d807bfbf608ee360e1dae2778aa16a0d8fb9`

## Kiểm lại quy tắc do AI hỗ trợ

P2/P3 cần tự chọn box, đối chiếu x/y/z và kích thước trong JSON, tính lại khoảng cách/đáy và kiểm camera/LiDAR. Hiện chưa thực hiện kiểm tay. Chạy lại: `python -X utf8 local/p3_stats.py`. Script hỗ trợ nằm local, không tự đưa dữ liệu VF lên fork.
