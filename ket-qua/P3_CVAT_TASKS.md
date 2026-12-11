# Task CVAT Day25

QC seed: `024` (chuỗi, giữ số 0 đầu). Task giữ pre-label gốc. P3 đã mở 11 lượt trên lo3/lo1/lo2, gồm 4 lượt kiểm bản cuối; xem audit_log.csv và model_defect_report.md. Lo1 dùng bản sửa trên task45 riêng.

| Lô | Task | Job | Frame | Cuboid |
|---|---|---|---:|---:|
| lo1 | [39](http://localhost:8080/tasks/39) | [job 39](http://localhost:8080/tasks/39/jobs/39) | 6 | 220 |
| lo2 | [40](http://localhost:8080/tasks/40) | [job 40](http://localhost:8080/tasks/40/jobs/40) | 6 | 145 |
| lo3 | [41](http://localhost:8080/tasks/41) | [job 41](http://localhost:8080/tasks/41/jobs/41) | 6 | 183 |
| lo4 | [42](http://localhost:8080/tasks/42) | [job 42](http://localhost:8080/tasks/42/jobs/42) | 6 | 170 |
| lo5 | [43](http://localhost:8080/tasks/43) | [job 43](http://localhost:8080/tasks/43/jobs/43) | 6 | 182 |
| lo6 | [44](http://localhost:8080/tasks/44) | [job 44](http://localhost:8080/tasks/44/jobs/44) | 6 | 192 |

Tổng cuboid là toàn bộ nhãn được nạp, có thể lớn hơn thống kê trong 50 m. Không tính tạo task/chạy script thành lượt mở box.

Lô lo2 không có pp_id trong nhãn gốc. Dùng local/day25_cvat_box_mapping.csv để đối chiếu frame + p<n> với CVAT shape ID. Mapping đã được kiểm theo tọa độ, góc và kích thước; mapping chỉ áp cho các task gốc hiện tại, không áp sau sửa/xóa box.

P3: vòng 1 lo4; vòng 2 lo3; vòng 3 lo1 và lo2.

Khi chốt bản sửa và đến T6, rút mẫu bằng `python scripts/qc_sample.py draw data --group 024 --fixed ket-qua --out ket-qua/qc.csv`. Không rút QC cuối trước khi sửa xong.

## Bản cuối sau pull a97386a

- lo1_fixed.json: [task45/job45](http://localhost:8080/tasks/45/jobs/45), 220 cuboid; giữ task39 gốc.
- lo2 giữ nguyên: task40/job40.
- P3 đã kiểm 2 box khác mỗi lô trên các bản cuối; tổng log gộp 25/40, còn 15 nếu không có lượt chưa được gộp.

## Cập nhật hồ sơ nhóm d1a040b

Dũng đã bổ sung 3 lượt lo4 và sửa rõ CVAT #58 = s01f59:p21. Tổng đã ghi 28/40 (P2=17, P3=11). Kế hoạch còn nêu 6 lượt T1 chưa có định danh audit; P1 cần đối chiếu trước khi dùng ngân sách còn lại. QC 60 box của P4 là lượt riêng.
