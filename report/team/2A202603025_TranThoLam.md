# Báo cáo cá nhân · Day 23

- Họ và tên: Trần Thọ Lâm
- MSSV: 2A202603025
- Nhóm: Đặng Anh Tuyền
- Khóa/lớp: K5 · L23

## Phần việc và bằng chứng

Phụ trách TODO-3 trong `src/kiem_cabin.py`, đối chiếu hai chiều giữa `events.csv` và `frames.csv`. Các quy tắc gồm nhãn ngoài tập giá trị, sự kiện cùng loại chồng nhau, sự kiện lệch nhãn frame và đoạn hành vi chưa có sự kiện phủ đủ thời lượng.

Khi kiểm riêng TODO-3 trên CAB-L01, grader khớp 3/3 lỗi CAB-L01-001, CAB-L01-003 và CAB-L01-009. Bốn cờ tạo ra gồm 3 lỗi riêng biệt và 1 cờ trùng, không có cờ nhầm; precision và recall của phép thử giới hạn này đều đạt 100%. Đây không phải kết quả của toàn bộ script.

Trên CAB-B01 có 7 cờ TODO-3: 1 chồng lấn, 2 thiếu sự kiện, 1 giá trị nhãn không hợp lệ và 3 sự kiện lệch nhãn frame. [Issue cá nhân](../../ket-qua/issue_2A202603025.csv) ghi đủ 7 cờ cùng kết luận và việc cần làm. Ảnh gốc tại các frame mẫu được lưu trong `ket-qua/issue/2A202603025/`; bảng nhãn và sự kiện được đối chiếu theo khóa clip/frame hoặc row.

Ảnh mẫu cho thấy sự kiện ngáp ở cab_1001 bị đặt lệch, cab_1003 thiếu sự kiện nhắm mắt, cab_1004 có nhãn gaze trống và nhãn mắt chưa khớp ảnh, cab_1007 có hai sự kiện nhắm mắt chồng nhau và một sự kiện kéo dài qua lúc mắt đã mở. Chưa kiểm từng frame của mọi đoạn bằng hình ảnh.

Khi tổng hợp, I025-002 được đối chiếu cùng I025-001 vì cùng lỗi ranh giới ngáp; I025-005 được đối chiếu cùng T039-002 vì cùng lỗi nhãn mắt. Các cờ cùng nguyên nhân không được coi là hai lỗi độc lập. Bảng đối chiếu nhóm giữ liên kết để tra lại.

## Điều rút ra

Cần kiểm cấu trúc sự kiện trước khi đối chiếu nội dung. Khoảng đảo hoặc quá ngắn đã được checker cơ bản báo cờ thì không tiếp tục báo lại như một lỗi nội dung độc lập. Vùng phủ của sự kiện đảo vẫn cần xét theo hai đầu đã sắp thứ tự để tránh báo nhầm thiếu sự kiện.

Khi sự kiện và nhãn frame không khớp, phải xem ảnh để xác định cần sửa ranh giới hay sửa nhãn. I025-005 là ví dụ: ảnh mẫu vẫn nhắm mắt trong khi nhãn ghi open, nên không nên rút ngắn sự kiện chỉ để khớp nhãn sai.

Phân công kiểm chéo là phần hồ sơ của Nguyễn Cao Ngọc Đức. Việc ký duyệt kết quả của thành viên cần được thực hiện trước khi nộp; báo cáo không ghi thay xác nhận cá nhân.
