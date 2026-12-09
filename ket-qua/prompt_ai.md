# Quy tắc kiểm EAR và kết quả thử

## 1. Prompt quy tắc QC — TODO-4 EAR

Prompt được chuẩn hóa từ mô tả TODO-4 để kiểm lại quy tắc EAR và chạy bộ thử bổ sung ngày 09/12/2026.

### Dữ liệu vào

Viết và kiểm tra hàm `todo4_dms_ear(L)` trong `src/kiem_cabin.py`. Dữ liệu DMS lấy từ `frames.csv` với các cột clip, frame, eye và `face_points.csv` với clip, frame, point_id, x, y, occluded, outside. Clip có tốc độ 30 fps. Dùng EAR_DIEM và ear_mat đã có trong cabin_chuan.py; trái/phải tính theo ảnh.

### Quy tắc lấy từ repo

Theo TODO-4, mức mở của mỗi mắt là trung vị EAR hợp lệ tại các frame eye=open trong chính clip đó. Báo đoạn có ít nhất 5 frame liên tiếp, nhãn eye=open nhưng EAR nhỏ hơn 45% mức mở. Xét riêng mắt trái và mắt phải; dùng đúng sáu điểm EAR mỗi mắt được khai báo trong EAR_DIEM. Không dùng một ngưỡng cố định cho mọi clip.

### Kết quả ra

Phát cờ bằng flag với phan=dms, doi_tuong là mã clip, vi_tri là start-end tính cả hai đầu, quy_tac=ear_vs_nhan. Ghi rõ mắt bị nghi vấn, mức mở và ngưỡng để đối chiếu. Nếu cả hai mắt cùng bị cờ trên đúng một đoạn thì ghi một dòng, kèm thông tin hai mắt. Cờ là yêu cầu kiểm ảnh, chưa tự quyết định cần sửa nhãn mắt hay điểm mặt.

### Ràng buộc

Chỉ sửa thân hàm TODO-4; giữ tên hàm và chữ ký (L). Dùng thư viện chuẩn và hàm sẵn có, không thêm dependency, không đọc ảnh/video trong checker. Không thay dữ liệu L và không xóa cờ của checker khác. Bỏ điểm Outside, tọa độ thiếu/không hữu hạn và EAR không tính được. Clip không có mức mở hợp lệ không được tự gán ngưỡng. Gộp theo số frame thật để frame thiếu dữ liệu ngắt đoạn.

## 2. Bộ thử 5 ca sai và 5 ca đúng

Các tọa độ thử là dữ liệu giả được dựng từ EAR mong muốn. Hai khóe mắt cách nhau 10 đơn vị; hai cặp điểm mí có khoảng đứng bằng 10 × EAR. Như vậy ear_mat tính lại đúng giá trị EAR dùng để dựng ca thử. Mỗi ca chạy riêng trên một clip, không dùng đáp án CAB-B01 để tạo dữ liệu thử.

| Ca | Dữ liệu thử | Cờ kỳ vọng | Cờ thực tế | Đoạn thực tế |
| --- | --- | ---: | ---: | --- |
| S1 | 20 frame mở EAR=0.3, sau đó hai mắt EAR=0.05 trong 5 frame vẫn ghi open | 1 | 1 | 20-24 |
| S2 | Chỉ mắt trái thấp trong 6 frame; mắt phải giữ EAR=0.3 | 1 | 1 | 20-25 |
| S3 | Chỉ mắt phải thấp trong 6 frame; mắt trái giữ EAR=0.3 | 1 | 1 | 20-25 |
| S4 | 5 frame EAR thấp ở đầu clip, sau đó 20 frame mở bình thường | 1 | 1 | 0-4 |
| S5 | Như S1 nhưng số frame bắt đầu từ 100 | 1 | 1 | 120-124 |
| D1 | EAR mở thấp ổn định 0.12, mô phỏng mức mở riêng của clip kính | 0 | 0 | Không có |
| D2 | EAR thấp chỉ 4 frame | 0 | 0 | Không có |
| D3 | EAR thấp nhưng nhãn đã là closed | 0 | 0 | Không có |
| D4 | Frame thiếu điểm ngắt hai đoạn EAR thấp, mỗi đoạn dài 3 frame | 0 | 0 | Không có |
| D5 | Sáu dòng EAR thấp bị thiếu một số frame ở giữa, tạo hai đoạn dài 3 frame | 0 | 0 | Không có |

Kết quả: 10/10 ca đạt. Năm ca sai tạo tổng cộng 5 cờ, năm ca đúng tạo 0 cờ. Đầu vào từng ca không bị thay đổi; FLAGS được khôi phục sau bộ thử. Kết quả này chỉ xác nhận các tình huống được dựng, không đại diện cho toàn bộ lỗi có thể gặp.

Lệnh chạy lại từ gốc repo:

```powershell
python src/thu_ear_2A202603039.py --out ket-qua/thu_ear_2A202603039.csv
```

Script thử được nộp tại `src/thu_ear_2A202603039.py`; kết quả từng ca ở `ket-qua/thu_ear_2A202603039.csv`.

## 3. Rà code và kết quả trên dữ liệu lab

Các điểm được xử lý trong bản cuối gồm ngưỡng riêng từng mắt/từng clip, ngắt đoạn khi thiếu frame thật, bỏ tọa độ không hợp lệ và gộp cờ khi hai mắt cùng bất thường trên một đoạn. Bộ thử bổ sung không phát hiện sai lệch nên chưa có sửa code checker sau lần thử này.

Trên CAB-L01, TODO-4 tạo cờ tại cab_9004:142-159. Sau khi tích hợp toàn bộ TODO bắt buộc, grader ghi precision 89,7%, recall 100% và 40/40 điểm script luyện. Trên CAB-B01, EAR tạo hai cờ tại cab_1003:154-171 và cab_1004:92-109. Ảnh mẫu của hai ca dẫn tới hai hướng xử lý khác nhau: kiểm điểm mí mắt ở ca đầu và kiểm nhãn eye ở ca sau. Chưa suy ra precision/recall CAB-B01 từ các ca này.
