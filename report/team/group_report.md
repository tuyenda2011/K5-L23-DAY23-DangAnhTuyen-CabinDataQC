# Hồ sơ gói dữ liệu cabin GĐ2 — Ô 4: QC tự động

- Nhóm: Đặng Anh Tuyền
- Khóa/lớp: K5 · L23
- Người tổng hợp: Đặng Anh Tuyền — 2A202603039
- Ngày lập: 09/12/2026
- Lô kiểm: CAB-B01
- Quy ước sử dụng: Day21-DMS, Day22-OMS, mô tả TODO-1 đến TODO-7 và `docs/ma-quy-tac.md` của repo Day23.

## 1. Phạm vi máy quét

Script đã tích hợp TODO-1 đến TODO-7. Kết quả chạy lại được đối chiếu với `ket-qua/report_CAB-B01.csv` và khớp toàn bộ nội dung các dòng CSV.

| Phần | Dữ liệu được quét | Số cờ | Cờ mức cao |
| --- | --- | ---: | ---: |
| Hồ sơ | 354 dòng manifest, 110 người, 56 phiếu, 354 dòng chia tập và 15 ô ma trận phủ | 27 | 24 |
| DMS | 8 clip, 2.880 frame, 11 sự kiện, 143.695 dòng điểm mặt | 15 | 13 |
| OMS | 40 ảnh, 264 annotation COCO, 1.632 dòng điểm pose | 12 | 12 |
| Tổng | Hồ sơ và nhãn của CAB-B01 | 54 | 49 |

Hồ sơ được kiểm về danh tính, phiếu đồng ý, chia tập và độ phủ. DMS được kiểm về thời lượng và khoảng sự kiện, quan hệ giữa sự kiện với frame, giá trị nhãn, EAR và cấu trúc điểm mặt. OMS được kiểm về thuộc tính person, ghế, mặt nạ dây và pose. Các quy tắc nâng cao chưa được triển khai.

Trên CAB-L01, grader ghi nhận 26/26 lỗi bắt buộc, 10 cờ trùng và 3 cờ nhầm trong 39 cờ. Precision bắt buộc đạt 89,7%, recall đạt 100%; điểm script luyện là 40/40. Đây là kết quả lô luyện có đáp án, không dùng làm precision hay recall của CAB-B01.

## 2. Mẫu đối chiếu và bằng chứng

[Issue list](../../ket-qua/issue_list.csv) chọn 31 cờ riêng biệt: 12 OMS, 13 DMS và 6 hồ sơ. Cách chọn gồm toàn bộ 12 cờ OMS mức cao, thêm mẫu DMS về sự kiện, EAR, điểm mặt và mẫu hồ sơ về phiếu, chia tập, ma trận phủ. [Bảng đối chiếu](../../ket-qua/doi_chieu_issue.csv) liên kết các issue với 54 cờ của report.

Trong mẫu, 25 cờ DMS/OMS có ảnh bằng chứng; 6 cờ hồ sơ dùng bảng, khóa dòng và cột liên quan. DMS được xem tại các frame mẫu nêu trong ghi chú, chưa xem từng frame của toàn bộ các đoạn. Bằng chứng và kết luận được tổng hợp từ các tệp cá nhân cùng phần rà bổ sung. Theo xác nhận của người tổng hợp Đặng Anh Tuyền ngày 09/12/2026, cả nhóm đã hoàn tất kiểm chéo theo phân công trong TEAM.md.

Cả 31 dòng hiện được ghi `loi_that`, theo nghĩa có lỗi nhãn hoặc hồ sơ liên quan cần xử lý. Tên cờ không nhất thiết chỉ đúng trường cần sửa. Chẳng hạn:

- `T039-001`: ảnh mẫu cho thấy mắt mở nhưng điểm mí mắt trái bị co dẹt; cần kiểm điểm mặt thay vì đổi nhãn mắt.
- `TEAM-001`: hai person cùng ghi S5, nhưng ảnh cho thấy một người ở S4; cần sửa seat của ann=18.
- `TEAM-002`: person ann=246 ghi S4 trong khi hông và mask dây ở S3; cần kiểm seat trước khi kết luận thiếu mặt nạ.
- `Q-083-003`: vùng thân bị che nên không đủ căn cứ giữ belt=fastened; không vẽ thêm mask qua vùng không nhìn thấy.

Tỷ lệ dòng có kết luận lỗi trong mẫu là 31/31, tương đương 100%. Mẫu được chọn có chủ đích và có các cờ dẫn tới lỗi ở trường khác, nên tỷ lệ này không đại diện cho precision của toàn bộ script. Chưa có đáp án CAB-B01 để tính precision/recall đầy đủ.

Chưa thực hiện mẫu kiểm độc lập ngoài các cờ của report: 0 mục. Vì vậy, chưa có cơ sở ước lượng tỷ lệ lỗi lọt trên CAB-B01. 21 cờ ngoài mẫu được ghi `ngoai_mau_chon` trong bảng đối chiếu, không được coi là đã xác nhận hoặc hợp lệ.

## 3. Rủi ro và giới hạn

Script chưa đánh giá đầy đủ độ khít của box, chất lượng polygon và nhãn thiếu hẳn khi không có đối tượng tham chiếu. Chưa triển khai các quy tắc nâng cao về danh tính, MAR/kịch bản, vị trí điểm và ghế theo hông.

EAR phụ thuộc vào chất lượng landmark và nhãn open dùng làm mức tham chiếu. Nếu các nhãn đó đã sai nhiều, ngưỡng có thể lệch; frame thiếu điểm cũng chưa được kiểm đủ bằng EAR. Cần kết hợp kiểm sự kiện, cấu trúc điểm và ảnh gốc.

Trên lô luyện, ba cờ nhầm còn lại gồm một ghi chú GPS không có tọa độ và hai cờ thiếu mặt nạ chưa khớp lỗi trong đáp án. Kiểm thiếu mặt nạ theo seat cũng có thể dẫn tới lỗi thuộc tính ghế hoặc belt như các ca nêu trên. Không sửa hàng loạt theo tên cờ.

Một số lỗi phiếu có nhiều clip liên quan nên sinh nhiều cờ cho cùng một nguyên nhân. Khi xử lý cần rà toàn bộ clip gắn với phiếu hoặc người đó. Dữ liệu đầu vào của bài vẫn được giữ nguyên; issue list là đề xuất xử lý, không phải nhật ký đã sửa xong.

## 4. Quyết định lô

**Hold — tạm giữ CAB-B01, chưa chuyển sang sử dụng hoặc phát hành.**

Lý do chính là hồ sơ đồng ý và tính độc lập của tập dữ liệu chưa bảo đảm. `I-DUC-002` liên quan phiếu C021 đã rút; `I-DUC-001` thiếu mã phiếu cho clip thật; `I-DUC-003` có phiếu không khớp người. `I-DUC-005` cho thấy P002 xuất hiện ở cả train và test, còn `I-DUC-004` là synthetic trong test. Đây là các việc cần xử lý trước khi xem xét Release.

Các lỗi nhãn như `T039-002`, `Q-083-004`, `I-213-005` và `I-213-008` cần được trả về bước sửa nhãn. Ô ma trận trong `I-DUC-006` mới có 7/10 clip thật, cần bổ sung dữ liệu hoặc ghi rõ giới hạn phạm vi sử dụng.

Trước khi xem xét lại quyết định lô, cần hoàn tất:

1. Đối chiếu các clip thiếu phiếu, sai người hoặc liên quan phiếu đã rút; xử lý theo quy trình hồ sơ.
2. Điều chỉnh phương án chia tập theo người và loại synthetic khỏi test trong bản dữ liệu xử lý được duyệt.
3. Thực hiện các chỉnh sửa đã thống nhất trên bản làm việc được phép; không thay dữ liệu đầu vào chuẩn của bài nộp.
4. Rà ảnh sau sửa, bổ sung kiểm ngoài cờ và chạy lại toàn bộ checker trên bản đã xử lý.
5. Cập nhật report, issue list và quyết định lô theo kết quả kiểm lại.

Ngày 09/12/2026, theo xác nhận của người tổng hợp Đặng Anh Tuyền, cả nhóm đã kiểm chéo và thống nhất quyết định Hold. Các lỗi nêu trong issue list vẫn cần xử lý và kiểm tra lại trước khi xem xét Release.
