# Báo cáo cá nhân · Day 23

- MSSV: 2A202603039
- Họ và tên: Đặng Anh Tuyền
- Tên nhóm: Chưa chốt
- Nhánh làm việc: `main` theo thống nhất dùng một nhánh của nhóm.
- Trạng thái: Đã khôi phục TODO-4 và bộ bằng chứng cá nhân từ bản tạm lưu của GitHub Desktop vào main; giữ nguyên TODO-1/2/3/5/6/7 của các thành viên khác. Đã sinh lại report của bản tích hợp đủ TODO-1 đến TODO-7; còn chờ kiểm chéo và hoàn thiện issue tổng, Ô 4.

## Phần việc và bằng chứng

### Quy tắc EAR đã thực hiện

Hoàn thành `todo4_dms_ear(L)` trong `src/kiem_cabin.py` theo mô tả TODO-4 và mã `ear_vs_nhan` trong `docs/ma-quy-tac.md`. Tính EAR bằng `ear_mat` cho từng mắt, lấy trung vị các giá trị hợp lệ ở frame `eye=open` làm mức mở riêng của mắt đó trong cùng clip. Gắn cờ đoạn ít nhất 5 frame liên tiếp có `eye=open` và EAR nhỏ hơn 45% mức mở. Hai mắt cùng bị cờ trên đúng một đoạn được ghi thành một dòng, có thông tin cả hai mắt.

Điểm Outside, thiếu tọa độ, tọa độ không hữu hạn và mắt có bề ngang bằng 0 không được dùng. Frame thiếu điểm hoặc thiếu số frame thực sẽ ngắt đoạn bất thường. Clip không có EAR hợp lệ ở nhãn open hoặc có trung vị bằng 0 được bỏ qua vì chưa có mức tham chiếu dùng được. Không thay đổi dữ liệu nạp trong `L`, `FLAGS` của checker khác, hàm dùng chung hoặc TODO của thành viên khác.

### Kết quả chạy lô luyện trước khi ghép vào main

| Chỉ số bắt buộc toàn script | Trước TODO-4 | Sau TODO-4 |
| --- | ---: | ---: |
| Tổng cờ | 30 | 31 |
| Trúng lỗi riêng biệt | 8/26 | 9/26 |
| Cờ nhầm | 22 | 22 |
| Precision | 26.7% | 29.0% |
| Recall | 30.8% | 34.6% |

Cờ mới duy nhất trên CAB-L01 là `cab_9004:142-159`, khớp lỗi nhãn mắt trong đáp án lô luyện. Không có cờ EAR mới trên clip kính EAR mở thấp. Các số liệu trên được đo riêng lúc chưa ghép TODO-3 có sẵn trên main và chưa tích hợp TODO-1/2/5/6/7; không dùng như kết quả của nhóm đã tích hợp đủ.

Đã kiểm tra độc lập 15 trường hợp và đều đạt, đồng thời kiểm tra đầu vào không bị thay đổi:

| Nhóm | Trường hợp | Kết quả mong đợi và thực tế |
| --- | --- | --- |
| 5 ca sai | Hai mắt thấp đúng 5 frame; chỉ mắt trái; chỉ mắt phải; hai đoạn tách nhau; số frame bắt đầu từ 100 | Sinh đúng đoạn cờ; hai mắt trùng đoạn chỉ có một dòng |
| 5 ca hợp lệ | Kính có EAR mở thấp ổn định; thấp chỉ 4 frame; nhãn closed; thiếu điểm giữa đoạn; thiếu frame giữa đoạn | Không cờ |
| 5 ca biên | Trung vị bằng 0; không có nhãn open; EAR đúng bằng 45% mức mở; điểm Outside ngắt đoạn; hai clip có mức mở khác nhau | Không cờ nhầm và không trộn chuẩn giữa clip |

Script thử và log nằm trong `local/2A202603039/verify_todo4.py` và `validation.txt` trên máy làm việc, được Git bỏ qua. Report chạy thử trước/sau và report CAB-B01 cũng chỉ lưu trong `local/2A202603039/`, chưa ghi đè report chính thức của nhóm.

### Cờ CAB-B01 đã đối chiếu

Danh sách riêng: [issue_2A202603039.csv](../../ket-qua/issue_2A202603039.csv). Bằng chứng là ảnh cắt từ video mô phỏng và ảnh có nhãn/landmark xuất qua `src/xem.py`, không phải ảnh do AI tạo. Việc xác nhận hình ảnh dùng các frame mẫu ghi rõ dưới đây, kết hợp kiểm bảng nhãn; chưa xem từng frame của toàn bộ các đoạn.

| Mã issue | Cờ và bằng chứng | Kết luận |
| --- | --- | --- |
| T039-001 | `cab_1003:154-171`; ảnh gốc mẫu 154/162/171 và landmark tại 162; mức mở mắt trái 0.2099, ngưỡng 0.0945 | Ảnh mẫu mắt mở, điểm mí mắt trái co dẹt. Kiểm/chỉnh điểm Bài 3; không đổi nhãn open chỉ vì EAR thấp |
| T039-002 | `cab_1004:92-109`; ảnh gốc mẫu 92/100/109 nhắm mắt trong khi cả 18 dòng nhãn ghi open; ngưỡng trái/phải 0.1339/0.1363 | Kiểm/chỉnh nhãn eye; cần rà từng frame trước khi sửa |
| T039-003 | Checker DMS cơ bản: `cab_1002:120-269`; `events.csv` row 4 có start=269, end=120; ảnh bổ sung tại 195 | Bảng sự kiện đảo khoảng; kiểm lại ranh giới từ video trước khi sửa |
| T039-004 | Checker DMS cơ bản: `cab_1005:141-146`; row 8 dài 6 frame, ảnh mẫu và nhãn half/closed/closed/closed/half/open | Chưa đủ 16 frame để gọi eyes_closed; phân biệt nhãn frame và điều kiện sự kiện |

TODO-4 chỉ tạo 2 cờ trên CAB-B01. Hai cờ bổ sung lấy từ checker DMS cơ bản đã có sẵn để đủ 4 dòng cá nhân, không triển khai thay phần TODO-3 của Lâm. Khi tổng hợp, Quang cần đối chiếu report cuối và loại trùng nếu thành viên khác cũng xác nhận hai cờ này.

## Kết quả sau khi tích hợp đủ nhóm

TODO-4 được khôi phục riêng từ bản tạm lưu `64e7c72`, còn issue và ảnh cá nhân từ `8616bac`; không áp dụng toàn bộ stash nên không ghi đè phần các bạn đã ghép trên main. Bản tạm lưu được giữ nguyên để dự phòng.

- Chạy lại 15 ca kiểm tra TODO-4: 15/15 đạt.
- CAB-L01: 39 cờ, 26 lỗi trúng riêng biệt, 10 cờ trùng, 3 cờ nhầm; precision bắt buộc 89.7%, recall 100%, điểm script luyện 40/40 theo grader. Cờ EAR mới khớp lỗi đã được TODO-3 phát hiện nên tăng số cờ trùng, không làm tăng số lỗi trúng riêng biệt.
- CAB-B01: report tái tạo có 54 cờ, trong đó 2 cờ `ear_vs_nhan` tại `cab_1003:154-171` và `cab_1004:92-109`. Đây là số cờ để kiểm tay, không phải 54 lỗi đã được xác nhận.
- Cả 4 issue cá nhân khớp mã quy tắc, đối tượng và vị trí trên report tái tạo; ảnh đính kèm được khôi phục đầy đủ.

## Điều rút ra

Một cờ EAR không tự quyết định cần sửa nhãn mắt hay điểm mặt: T039-001 và T039-002 cùng mã `ear_vs_nhan` nhưng hướng xử lý khác nhau. Phải xem ảnh gốc bên cạnh ảnh có landmark vì dấu điểm có thể che mắt. Ngưỡng riêng từng mắt, từng clip giúp tránh coi EAR thấp do kính là lỗi.

Giới hạn: nếu nhiều frame open đã sai thì trung vị tham chiếu cũng có thể sai. Clip không có mức mở hợp lệ, mắt thiếu điểm hoặc nhãn không phải open không được TODO-4 kiểm. Hai mắt đều sai điểm theo cùng cách có thể bỏ lọt lỗi. Cần kết hợp TODO-3/5 và kiểm tay; mọi đề xuất sửa trong issue hiện chưa tác động dữ liệu đầu vào.

## Chạy lại và bàn giao

Trên máy hiện tại, `python` trỏ đến Windows App Alias chưa chạy được; dùng Python có sẵn tại `D:/Miniconda/python.exe` và `-X utf8` để in tiếng Việt. Có thể thay bằng Python môi trường riêng đã cài dependency trên máy khác.

```powershell
New-Item -ItemType Directory -Force local/2A202603039
& D:/Miniconda/python.exe -X utf8 src/kiem_cabin.py luyen/CAB-L01 --out local/2A202603039/r_luyen.csv
& D:/Miniconda/python.exe -X utf8 src/cham_report.py local/2A202603039/r_luyen.csv luyen/dap_an_CAB-L01.csv
& D:/Miniconda/python.exe -X utf8 src/kiem_cabin.py lo/CAB-B01 --out local/2A202603039/r_CAB-B01.csv
```

Phần còn chờ: kiểm chéo, gom issue, thống nhất quyết định lô và điền Ô 4. Nếu code tiếp tục thay đổi, cần chạy lại grader và report rồi đối chiếu issue. Ô 5 là tự đánh giá riêng của Tuyền, cần Tuyền điền và nộp trên LMS; không tự ghi thay mức tự chấm.
