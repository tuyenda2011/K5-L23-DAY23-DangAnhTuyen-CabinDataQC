# Báo cáo cá nhân · Day 23

- MSSV: 2A202603083 · Nguyễn Thanh Quang
- Phạm vi: TODO-6; rà OMS; cross-review TODO-5/7; issue cá nhân và tổng hợp nhóm.
- Branch: `quang-seatbelt`
- Commit gốc: `053a7ab10a02f2e9d4e3d94ffc7180fd549e4da9`
- Handoff HEAD: `a092c86`; cập nhật TODO-6: `69f3253`; đồng bộ `origin/main`: `6b9a51d`.
- Draft PR [#1](https://github.com/tuyenda2011/K5-L23-Day23-2A202603039-DangAnhTuyen-Cabin-Data-QC/pull/1), target `main`, chưa merged.

## TODO-6 và lô luyện

Ba rule bắt buộc: `thieu_mat_na`, `mat_na_phu_tay`, `mat_na_trung`. Polygon được rasterize theo kích thước ảnh COCO; không dùng bbox thay mask. Belt chỉ ghép cùng ảnh/seat, wrist chỉ xét Visible, overlap đo bằng pixel / diện tích mask nhỏ. Không hardcode ID.

- CAB-L01 ảnh 3 ann=19: hông 12/13 Visible có trung điểm vùng S5, và diagonal S5 ann=20 đã tồn tại. Thuộc tính seat=S4 sai, dây không thiếu.
- CAB-L01 ảnh 13 ann=73: person `occluded=true`, cả hai hông `occluded=1`; đáp án yêu cầu `belt=unknown`. Không đủ căn cứ để suy ra dây thiếu.
- Rule mới dùng hip midpoint trong sơ đồ ghế khi hai hông Visible; person bị che mà hông không Visible thì không suy diễn thiếu dây. Person occluded nhưng hông Visible vẫn được kiểm.

Grader CAB-L01 cho TODO-6: **TP=2, FP=0, FN=0; precision=100%, recall=100%** trên hai lỗi có ground truth (một missing mask, một mask phủ cổ tay). `mat_na_trung` không có đáp án CAB-L01. Checker tích hợp toàn bộ: 41 cờ, precision bắt buộc **45.0%**, recall **69.2% (18/26)**, **15/40** điểm tổng script; TODO-1/2 còn làm hụt phần lớn recall. Chỉ số toàn checker không đại diện riêng TODO-6.

## CAB-B01, report và issue nhóm

`ket-qua/report_CAB-B01.csv` trên main có 72 cờ; checker hiện tại từ HEAD sinh 82. Toàn bộ 72 official tái tạo được, còn 10 cờ mới (7 DMS, 3 TODO-6); OMS mức cao tăng từ 7 lên 10. Tuyền được phân công sinh report chính thức, vì vậy file official chưa bị ghi đè.

Bản checker cá nhân tạo 82 cờ, gồm 10 OMS mức cao. Đã rà 8 cờ OMS cũ (ảnh 3,9,12,17,19,21,33,38) và 4 cờ TODO-7 của Tá (23,26,28,31). Trang offline [visual_review.html](../../local/2A202603083/visual_review.html) hiển thị gốc/overlay/crop, mã issue và câu hỏi.

CSV cá nhân có 8 issue riêng, 11 cột, UTF-8 và evidence path đã kiểm:

- 5 lỗi đã xác định: ảnh 3 (seat ann=18), 9 (child/S1), 12 (thiếu belt attribute), 17 (thiếu diagonal S2), 38 (seat ann=246 thực tế S3).
- 3 pending: ảnh 19 (mask overlap có thể là vùng khóa dây), 21 (mask có phủ pixel cổ tay nhìn thấy không), 33 (belt không kiểm được khi hông bị che).

Bản draft nhóm trong `local/2A202603083/issue_list_draft_available.csv`: 22 dòng/22 khóa duy nhất từ Đức, Tá, Quang. Bao phủ 10/10 cờ OMS cao của checker hiện tại; 8 có kết luận, 2 pending (ảnh 19/21). Chưa xuất `ket-qua/issue_list.csv`: issue Lâm còn là mẫu và issue Tuyền chưa có; report official cũng lệch 10 cờ. Công cụ `prepare_group_issue_list.py` chỉ tạo local draft.

## Kiểm thử, cross-review và hồ sơ

- `python -m pytest -q tests local/2A202603083/tests/test_todo6.py`: **22 passed** (10 repository + 12 TODO-6 fixtures).
- `python -m py_compile src/kiem_cabin.py`: thành công.
- `ta-landmark-pose` chưa có trên remote. TODO-5/7 đã tích hợp vào main; ảnh 23,26,28,31 được rà theo rule và evidence trong `cross_review_ta.md`. Đây là nhận xét của Quang, chưa phải response/approval của Tá.
- Ô 5 `local/tu_cham_2A202603083.csv` giữ điểm trống cho Quang tự xác nhận. Không đưa lên GitHub. `group_report.md` còn là mẫu trống; Tuyền cần hoàn thiện Ô 4 sau khi đồng bộ report.

Trạng thái: **NEEDS_HUMAN_REVIEW** vì Quang cần xác nhận ảnh 19/21/33. Sau đó còn cần Đức kiểm chéo TODO-6, Tuyền tái sinh report và CSV issue thực của Lâm/Tuyền để chuyển sang **READY_FOR_GROUP_REVIEW**. Chưa **READY_FOR_SUBMISSION**; còn thiếu report khớp code, issue đủ 5 người/ít nhất 20 issue với kết luận OMS 100%, Ô 4 và Quang tự chốt Ô 5.
