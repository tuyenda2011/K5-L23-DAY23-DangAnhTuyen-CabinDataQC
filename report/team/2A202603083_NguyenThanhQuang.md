# Báo cáo cá nhân · Day 23

- Họ và tên: Nguyễn Thanh Quang
- MSSV: 2A202603083
- Nhóm: Đặng Anh Tuyền
- Khóa/lớp: K5 · L23

## Phần việc và bằng chứng

Phụ trách TODO-6 về mặt nạ dây an toàn và rà các cờ OMS cơ bản. Ba quy tắc được kiểm là person ghi fastened nhưng không có mask diagonal cùng ghế, mask dây chéo phủ cổ tay Visible và hai mask giao nhau hơn 30% diện tích mask nhỏ hơn.

Mask được dựng từ polygon COCO theo kích thước ảnh gốc. Điểm cổ tay lấy từ pose bằng person_ann_id; chỉ dùng điểm có tọa độ, không Occluded và không Outside. Tỷ lệ giao được tính trên pixel, không dùng tỷ lệ giao box thay cho mặt nạ.

Trên CAB-L01, riêng TODO-6 tạo 4 cờ: 2 cờ khớp hai lỗi có đáp án, 2 cờ thiếu mask không khớp lỗi trong đáp án. Precision của phần này là 50%, recall là 100% trên hai lỗi có nhãn. Chưa có lỗi mặt nạ trùng trong đáp án để đánh giá riêng quy tắc đó.

Trên CAB-B01, TODO-6 tạo 5 cờ gồm 3 thiếu mask, 1 phủ tay và 1 mask trùng. [Issue cá nhân](../../ket-qua/issue_2A202603083.csv) có 6 dòng, gồm các cờ được chọn của TODO-6 và hai cờ OMS cơ bản về thiếu thuộc tính belt, trẻ ở ghế lái. Ảnh bằng chứng nằm trong `ket-qua/issue/2A202603083/`.

## Kết quả đối chiếu

Ở ảnh 17, person S2 ghi fastened và ảnh có dây chéo nhưng annotation chỉ có mask lap S2. Ảnh 19 có hai mask lap S1 bị lặp, tỷ lệ giao trên mask nhỏ hơn là 0.916286. Ảnh 21 được đối chiếu bằng vùng cắt ảnh gốc cạnh overlay, cho thấy mask dây phủ phần cổ tay nhìn thấy. Ảnh 12 thiếu khóa belt trong annotation; ảnh 9 có mâu thuẫn age=child tại seat=S1.

Ảnh 33 cần xử lý thuộc tính belt vì vùng thân bị che, không đủ căn cứ ghi fastened; không vẽ thêm mask vào vùng không nhìn thấy. Ảnh 38 được nhóm bổ sung thành TEAM-002: hông nằm ở S3 nhưng person ghi S4, trong khi mask đã ghi S3. Hướng xử lý là kiểm seat của person trước khi thêm mặt nạ.

Bản tích hợp của nhóm có 54 cờ, trong đó 12 cờ OMS mức cao. Issue tổng đã bao phủ đủ 12 cờ này. Các đề xuất sửa mới được ghi trong hồ sơ, chưa thay đổi dữ liệu đầu vào.

## Điều rút ra

Điểm cổ tay nằm trong polygon chỉ là dấu hiệu cần xem ảnh; kết luận phải dựa vào pixel tay và dây nhìn thấy. Cờ thiếu mask cũng có thể xuất phát từ seat hoặc belt sai. Cần chọn đúng trường cần xử lý thay vì bổ sung mask theo mọi cờ.

Phân công kiểm chéo là TODO-5/7 của Lê Trung Tá. Báo cáo ghi kết quả đối chiếu dữ liệu và ảnh; xác nhận kiểm chéo của thành viên cần được thực hiện trước khi nộp.
