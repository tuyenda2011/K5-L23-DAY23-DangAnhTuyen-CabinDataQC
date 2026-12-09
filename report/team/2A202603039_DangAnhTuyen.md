# Báo cáo cá nhân · Day 23

- Họ và tên: Đặng Anh Tuyền
- MSSV: 2A202603039
- Tên nhóm: Đặng Anh Tuyền
- Khóa/lớp: K5 · L23

## Phần việc và bằng chứng

Phần việc được giao là TODO-4, đối chiếu EAR với nhãn mắt trong các clip DMS. Công việc còn gồm ghép bài của các thành viên vào nhánh `main`, chạy lại script và tổng hợp danh sách issue của nhóm. Các kết quả dưới đây dựa trên lần chạy script và bằng chứng đã lưu. Ngày 09/12/2026, người tổng hợp xác nhận cả nhóm đã hoàn tất kiểm chéo và thống nhất Hold.

Với TODO-4, mức mắt mở được tính riêng cho từng mắt trong từng clip, bằng trung vị EAR của các frame có nhãn `eye=open`. Script báo cờ khi EAR thấp hơn 45% mức mở trong ít nhất 5 frame liên tiếp mà nhãn vẫn là `open`. Cách tính này giúp tránh báo nhầm ở clip có người đeo kính và EAR mở vốn thấp. Frame thiếu điểm hoặc có điểm Outside không được dùng để nối thành một đoạn bất thường.

Phần code nằm trong hàm `todo4_dms_ear(L)` của `src/kiem_cabin.py`, dùng mã quy tắc `ear_vs_nhan`. Các đề xuất sửa được ghi trong [issue cá nhân](../../ket-qua/issue_2A202603039.csv); dữ liệu đầu vào vẫn được giữ nguyên.

## Kết quả thử

Khi chỉ bổ sung TODO-4 vào bản cơ bản, kết quả trên CAB-L01 thay đổi như sau:

| Chỉ số | Trước TODO-4 | Sau TODO-4 |
| --- | ---: | ---: |
| Số cờ | 30 | 31 |
| Số lỗi bắt được | 8/26 | 9/26 |
| Precision bắt buộc | 26,7% | 29,0% |
| Recall bắt buộc | 30,8% | 34,6% |

Cờ bổ sung là đoạn `cab_9004:142–159`, khớp lỗi nhãn mắt trong đáp án lô luyện. Đây là kết quả thử riêng TODO-4, chưa phải kết quả sau khi ghép đủ bài nhóm.

Phần EAR đã qua 15 ca thử: 5 ca cần báo cờ, 5 ca hợp lệ và 5 ca kiểm tra ranh giới. Các ca này gồm hai mắt cùng bất thường, chỉ một mắt bất thường, đoạn đủ hoặc chưa đủ 5 frame, clip có EAR mở thấp do kính, frame thiếu điểm và các clip có mức mở khác nhau. Kết quả đều đúng với dự kiến. Script thử và log lưu ở `local/2A202603039/` trên máy làm việc, không nằm trong hồ sơ Git.

Sau khi ghép đủ TODO-1 đến TODO-7, script tạo 39 cờ trên CAB-L01. Grader ghi nhận 26/26 lỗi bắt buộc, 10 cờ trùng và 3 cờ nhầm; precision đạt 89,7%, recall đạt 100%. Cờ EAR trùng với một lỗi TODO-3 đã phát hiện nên không làm tăng số lỗi bắt được. Điểm 40/40 là kết quả script trên lô luyện, không phải điểm toàn bài hay kết quả chấm CAB-B01.

## Các cờ CAB-B01 thuộc phạm vi được giao

| Issue | Kết quả đối chiếu | Hướng xử lý |
| --- | --- | --- |
| T039-001 — `cab_1003:154–171` | Ảnh mẫu tại frame 154, 162 và 171 cho thấy mắt mở. Tại frame 162, điểm mí mắt trái bị co dẹt nên EAR thấp | Kiểm tra lại điểm mí mắt trái theo ảnh gốc; giữ nhãn `open` ở các frame mẫu |
| T039-002 — `cab_1004:92–109` | Ảnh mẫu tại frame 92, 100 và 109 cho thấy mắt nhắm, nhưng cả 18 dòng nhãn đều ghi `open` | Rà từng frame để sửa nhãn mắt cho đúng, thay vì sửa điểm mặt chỉ để tăng EAR |
| T039-003 — `cab_1002:120–269` | Dòng 4 của `events.csv` có start=269 và end=120 | Xem lại ranh giới sự kiện phone rồi sửa start/end |
| T039-004 — `cab_1005:141–146` | Sự kiện eyes_closed chỉ dài 6 frame; ảnh frame 143 nhắm mắt và frame 146 đã mở | Kiểm tra đoạn này như một lần chớp mắt, không giữ sự kiện eyes_closed nếu chưa đủ 16 frame |

Hai cờ đầu do TODO-4 tạo ra. Hai cờ còn lại lấy từ checker DMS cơ bản để kiểm tra thêm bảng sự kiện. Bằng chứng gồm ảnh gốc cắt từ video mô phỏng, ảnh có landmark và các dòng dữ liệu tương ứng. Ảnh được đối chiếu tại các frame mẫu đã nêu; chưa kiểm tra từng frame trong toàn bộ các đoạn.

## Phần tổng hợp của nhóm

Sau khi ghép đủ code, [report CAB-B01](../../ket-qua/report_CAB-B01.csv) có 54 cờ. [Issue list tổng](../../ket-qua/issue_list.csv) hiện chọn 31 cờ riêng biệt, gồm đủ 12 cờ OMS mức cao. Tệp của Lâm đã thay các dòng ví dụ bằng 7 cờ thực tế; bản tổng liên kết các cờ cùng nguyên nhân để tránh đếm lặp. Các nhận xét bổ sung được ghi trong từng issue và đã được nhóm xác nhận kiểm chéo ngày 09/12/2026.

Khi tổng hợp, có hai ca cần chú ý: ảnh OMS 3 báo trùng ghế nhưng cần sửa seat của person, còn ảnh 38 báo thiếu mặt nạ nhưng đã có dây ở S3 và cần kiểm lại seat của person đang ghi S4. Vì vậy, việc cần làm phải dựa vào ảnh và dữ liệu liên quan, không chỉ theo tên cờ của script.

## Điều rút ra

Hai cờ EAR cho thấy cùng một quy tắc có thể dẫn đến hai cách sửa khác nhau. Ở T039-001, vấn đề nằm ở điểm mặt; ở T039-002, vấn đề nằm ở nhãn mắt. Cần đặt ảnh gốc cạnh ảnh có landmark để nhìn rõ trước khi quyết định sửa gì.

Quy tắc này vẫn có thể bỏ lọt lỗi nếu nhiều frame `open` đã sai, làm mức tham chiếu bị lệch. Những clip thiếu điểm hoặc không có mức mắt mở hợp lệ cũng chưa được kiểm đầy đủ bằng EAR. Nhóm cần kết hợp kết quả TODO-3, TODO-5 và xem ảnh để xử lý các trường hợp đó.

Ô 4 đã ghi quyết định Hold theo bằng chứng hiện có và xác nhận của nhóm. Nếu code thay đổi, cần sinh lại report rồi rà lại issue. Ô 5 được lưu riêng trong `local/tu_cham_2A202603039.csv` để nộp trên LMS.
