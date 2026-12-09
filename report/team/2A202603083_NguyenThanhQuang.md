# Báo cáo cá nhân · Day 23

- MSSV: 2A202603083
- Họ và tên: Nguyễn Thanh Quang
- Nhóm: Day 23 · Cabin Data QC
- Phạm vi: TODO-6 mặt nạ dây an toàn; rà cờ OMS cơ bản; issue riêng và evidence.
- Branch: `quang-seatbelt`
- Commit gốc phân công: `053a7ab10a02f2e9d4e3d94ffc7180fd549e4da9`
- Commit triển khai và evidence: `9f88c5e` (`feat(oms-qc): implement seatbelt mask checks and role Quang evidence`).
- Draft PR: https://github.com/tuyenda2011/K5-L23-Day23-2A202603039-DangAnhTuyen-Cabin-Data-QC/pull/1 (target `main`).

## Phần việc và bằng chứng

Đã triển khai ba quy tắc bắt buộc trong `todo6_bai2_mat_na(L)`:

1. `thieu_mat_na`: ghép person và mask trong cùng image; chỉ xét `belt=fastened`, seat đã có và mask `part=diagonal` cùng seat. Không suy đoán khi seat thiếu, không dùng mask ghế khác hoặc dây ngang.
2. `mat_na_phu_tay`: nối pose bằng `person_ann_id`, chỉ xét point 10/11 có tọa độ và `occluded=0`, `outside=0`; rasterize segmentation theo width/height COCO, hỗ trợ nhiều polygon và kiểm pixel chứa điểm. Đây là ứng viên QC, không tự kết luận lỗi nhãn.
3. `mat_na_trung`: so mọi cặp seatbelt trong cùng ảnh, mỗi cặp một lần, dùng pixel giao chia diện tích mask nhỏ hơn và điều kiện nghiêm ngặt `> 0.30`. Mask rỗng hoặc polygon không hợp lệ được bỏ qua.

Các import/helper mới nằm trong thân hàm TODO-6. Không sửa `requirements.txt`, checker khác hoặc dữ liệu đầu vào. Bộ test fixture riêng có 11 test trong `local/2A202603083/tests/test_todo6.py`. Evidence ảnh overlay lưu trong `ket-qua/issue/2A202603083/`; issue riêng ở `ket-qua/issue_2A202603083.csv`.

## Kiểm thử và lô luyện

Baseline CAB-L01: 30 cờ tổng; grader chính thức cho toàn checker ghi precision bắt buộc 26.7%, recall 30.8% (8/26), F1 33.3%. TODO-6 baseline không phát cờ.

Sau TODO-6: 34 cờ tổng; precision bắt buộc toàn checker 29.4%, recall 38.5% (10/26), F1 33.3%. Grader ghép được 2/2 lỗi TODO-6 có ground truth trong CAB-L01: một thiếu mask và một mask phủ tay. Riêng trên hai lỗi có nhãn này, TODO-6 có 4 dự đoán, TP=2, FP=2, FN=0; precision 50%, recall 100%, F1 66.7%. Hai cờ thiếu mask image 3 và 13 chưa có dòng đáp án tương ứng; đã xem overlay nhưng để pending review, không tính là lỗi đã xác nhận. CAB-L01 không có ground truth cho `mat_na_trung`, nên không thể báo precision/recall đầy đủ cho cả ba quy tắc.

## CAB-B01

Chạy bản cá nhân tạo 69 cờ tổng; trong đó 8 cờ OMS: 3 từ OMS cơ bản và 5 TODO-6 (3 `thieu_mat_na`, 1 `mat_na_phu_tay`, 1 `mat_na_trung`). Đây là report cá nhân, không phải report chính thức của nhóm và không có ground truth CAB-B01.

Đã xem overlay cho các cờ OMS được chọn. Năm dòng issue đánh dấu AI-assisted trong CSV có bằng chứng trực quan hoặc thiếu trường annotation rõ ràng; issue cổ tay image 21 vẫn cần xác nhận người vì vị trí điểm trong polygon chỉ là ứng viên. Image 38 (person S4 và mask diagonal S3) cũng pending vì có thể là lỗi seat annotation, ngoài phạm vi TODO-6. Không tuyên bố precision/recall CAB-B01.

## Issue, evidence và kiểm chéo

Issue cá nhân có 6 dòng: 5 AI-assisted findings và 1 pending xác nhận người. Các issue Q-083-001 đến Q-083-006 dẫn tới evidence tồn tại. Cờ thiếu mask image 17 và 33, overlap image 19, thiếu belt attribute image 12, và child ở S1 image 9 đã được chọn để nhóm duyệt.

Cross review TODO-5/7 của Lê Trung Tá: `PENDING_CROSS_REVIEW`; branch `ta-landmark-pose` chưa có trên remote tại thời điểm kiểm tra. Phản hồi của Nguyễn Cao Ngọc Đức cũng chưa có. Không sửa code hoặc issue ngoài phạm vi.

Issue list nhóm và coverage OMS cao: `WAITING_FOR_GROUP_INTEGRATION`. `ket-qua/report_CAB-B01.csv` và các issue riêng của thành viên khác chưa được bàn giao trong workspace; chưa tổng hợp hoặc sửa issue list chính thức.

## Hạn chế và bước tiếp theo

- Cần người phụ trách xem lại các ứng viên `mat_na_phu_tay`, các trường hợp belt thiếu căn cứ và seat/person lệch trên ảnh.
- Cần Tuyền tích hợp nhánh, chốt phiên bản script và sinh report CAB-B01 chính thức; sau đó Quang đối chiếu toàn bộ cờ OMS mức cao để hoàn thiện issue list nhóm.
- `local/tu_cham_2A202603083.csv` đã chuẩn bị với phần điểm để trống cho thành viên tự xác nhận. Không commit Ô 5.
- Chưa nhận được kiểm chéo, chưa có commit bàn giao, PR hoặc submission audit hoàn chỉnh.
