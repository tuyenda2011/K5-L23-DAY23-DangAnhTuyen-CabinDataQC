# Báo cáo cá nhân Day 23 · Nguyễn Cao Ngọc Đức

Mã học viên `2A202603178` · Lớp K5 · L23 · Nhóm theo [TEAM.md](../../TEAM.md)

## Phần việc và bằng chứng

- TODO-1 kiểm mã phiếu, người đứng tên, sáu mục tick, người tick và trạng thái phiếu cho nguồn real.
- TODO-2 kiểm synthetic trong test, rò rỉ `person_id` và số clip thật theo từng ô của ma trận phụ kiện × ánh sáng.
- Phần TODO-1/2 khớp 9/9 lỗi thuộc phạm vi trên CAB-L01, 0 cờ nhầm. Có 17 cờ, trong đó 8 cờ trỏ lại một lỗi gốc đã được tính điểm.
- [Danh sách issue cá nhân](../../ket-qua/issue_2A202603178.csv) ghi sáu ca CAB-B01 đối chiếu bằng khóa dòng và cột. [Prompt và bộ thử của nhóm](../../ket-qua/prompt_ai.md) ghi quy tắc EAR cùng 5 ca sai và 5 ca đúng; kết quả đó thuộc TODO-4, không phải phép thử riêng phần hồ sơ.

## Điều rút ra

Ở `I-DUC-003`, phiếu C001 có tồn tại và còn hiệu lực, nhưng `person_id` bên phiếu là P001 trong khi `cab_2094.mp4` là P002. Cờ này cần đối chiếu mã người ở cả hai bảng trước khi chấp nhận clip. Với `I-DUC-005`, hai clip của P002 thuộc hai tập khác nhau. Cách chia lại phải theo người để giữ tập test độc lập.

Bản tích hợp đã bỏ lời gọi `hoso_thieu_phieu_co_ban` trong `main()` để tránh gắn cờ thiếu phiếu cho synthetic. Kết quả ở trên thuộc phần việc cá nhân. Kết quả nhóm và các issue cuối sẽ được đối chiếu lại từ report của phiên bản đã tích hợp.
