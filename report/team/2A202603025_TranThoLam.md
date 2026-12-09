# Báo cáo cá nhân · Day 23

- **MSSV:** 2A202603025
- **Họ và tên:** Trần Thọ Lâm
- **Tên nhóm:** K5 · L2–L3 (Nhóm Đặng Anh Tuyền)

## Phần việc và bằng chứng

- **Phạm vi thực hiện (TODO-3 – DMS):** Cài đặt hàm `todo3_dms_su_kien_vs_frame(L)` trong tệp `src/kiem_cabin.py` để đối chiếu hai chiều giữa bảng sự kiện (`dms/events.csv`) và nhãn từng khung hình (`dms/frames.csv`), bao gồm 4 quy tắc kiểm tra theo `docs/ma-quy-tac.md`:
  1. `gia_tri_khong_hop_le`: Kiểm tra nhãn frame nằm ngoài tập `GIA_TRI` (`eye`, `mouth`, `head`, `gaze`) và tên sự kiện ngoài danh mục `SU_KIEN`.
  2. `chong_lan`: Phát hiện hai sự kiện cùng loại bị giao nhau về mặt thời gian/frame trên cùng một clip.
  3. `su_kien_vs_frame`: Đối chiếu từ sự kiện sang frame — sự kiện `eyes_closed` không được chứa frame `eye=open`; sự kiện `yawn` và `phone` phải có tối thiểu 50% số frame tương ứng gắn nhãn `mouth=yawn` hoặc `gaze=phone`.
  4. `frame_thieu_su_kien`: Đối chiếu từ frame sang sự kiện — các chuỗi liên tục `eye=closed` (tối thiểu 16 frame), `mouth=yawn` (tối thiểu 30 frame) và `gaze=phone` (tối thiểu 30 frame) nhưng không được sự kiện cùng loại phủ ít nhất 50% độ dài đoạn.
- **Kết quả kiểm thử & đối chiếu bằng chứng:**
  - Trên lô luyện `luyen/CAB-L01`: Đạt **100% Recall và 100% Precision** cho phần TODO-3 (bắt trúng toàn bộ các ca lỗi `CAB-L01-001`, `CAB-L01-003`, `CAB-L01-009` và phát sinh **0** cờ dư).
  - Trên lô chính thức `lo/CAB-B01`: Script phát hiện **7 cờ** thuộc phạm vi TODO-3 (gồm 1 `chong_lan`, 2 `frame_thieu_su_kien`, 1 `gia_tri_khong_hop_le`, 3 `su_kien_vs_frame`). Toàn bộ các cờ đã được mở video kiểm tra trực quan, lưu ảnh bằng chứng tại thư mục `ket-qua/issue/2A202603025/` và tổng hợp kết luận chi tiết trong `ket-qua/issue_2A202603025.csv`.
- **Kiểm chéo:** Rà soát logic và đối chiếu bằng chứng phần hồ sơ (`todo1_hoso_phieu`, `todo2_hoso_chia_tap_ma_tran`) của thành viên Nguyễn Cao Ngọc Đức (`2A202603178`).

## Điều rút ra

- **Cờ cần kiểm tay và bài học xử lý trùng lặp quy tắc:** Khi đối chiếu sự kiện với nhãn từng frame, một sự kiện bị lỗi cấu trúc từ trước (như `end < start` hoặc độ dài ngắn hơn ngưỡng tối thiểu `SO_FRAME_TOI_THIEU`) dễ làm sinh thêm cờ dư ở bước kiểm tra nội dung frame. Do đó, cần tách bạch phạm vi: sự kiện quá ngắn đã được `dms_bang_su_kien` gắn cờ `su_kien_qua_ngan` thì bỏ qua ở bước kiểm tra tỷ lệ nhãn bên trong, đồng thời vẫn tính vùng phủ `(min(start, end), max(start, end))` của sự kiện đảo ngược để tránh báo nhầm lỗi `frame_thieu_su_kien`.
- **Lỗi có thể bỏ lọt nếu chỉ dựa vào script tự động:** Các trường hợp ranh giới hành vi (ví dụ tài xế đeo kính râm khiến điểm đặc trưng mắt bị nhiễu làm nhãn `eye` nhảy giữa `open` và `closed`, hoặc hành vi ngáp/nhìn điện thoại bị ngắt quãng 1–2 frame do che khuất) có thể làm tỷ lệ khớp frame dao động quanh ngưỡng 50% hoặc chia nhỏ chuỗi liên tục dưới ngưỡng tối thiểu. Những ca sát ngưỡng này bắt buộc phải mở video tại đúng khoảng frame bị gắn cờ để đối chiếu trực tiếp trước khi kết luận sửa nhãn hay giữ nguyên.