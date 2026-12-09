# Báo cáo cá nhân · Day 23

- MSSV: 2A202603083 · Nguyễn Thanh Quang
- Phạm vi: TODO-6; rà OMS; cross-review TODO-5/7; issue cá nhân và tổng hợp nhóm.
- Branch: `quang-seatbelt`
- Commit gốc: `053a7ab10a02f2e9d4e3d94ffc7180fd549e4da9`
- Commit refinement TODO-6: `69f3253`; merge latest main vào branch (không merge vào main): `a38099d`.
- PR [#1](https://github.com/tuyenda2011/K5-L23-Day23-2A202603039-DangAnhTuyen-Cabin-Data-QC/pull/1), chưa merged. PR từng bị đóng khi main bị force-update và GitHub không tìm thấy history chung; branch nay đã nhận main mới nhất.

## TODO-6 và CAB-L01

Ba rule: `thieu_mat_na`, `mat_na_phu_tay`, `mat_na_trung`. Polygon được rasterize theo kích thước ảnh COCO; không dùng bbox thay mask. Belt chỉ ghép cùng ảnh/seat, wrist chỉ xét Visible, overlap đo bằng pixel chia diện tích mask nhỏ. Không hardcode ảnh hoặc annotation ID.

- CAB-L01 ảnh 3 ann=19: hông 12/13 Visible có trung điểm trong vùng S5 và diagonal S5 ann=20 đã tồn tại. `seat=S4` là thuộc tính sai, dây không thiếu.
- CAB-L01 ảnh 13 ann=73: person `occluded=true`, cả hai hông `occluded=1`; đáp án yêu cầu `belt=unknown`. Không có căn cứ ảnh để suy ra thiếu dây.
- Quy tắc mới dùng vị trí hông khi Visible; với person bị che và hông không Visible thì không suy diễn thiếu dây. Person `occluded=true` nhưng hông Visible vẫn được xét.

TODO-6 CAB-L01 có **TP=2, FP=0, FN=0; precision=100%, recall=100%** trên hai lỗi có ground truth (missing mask và mask phủ cổ tay). `mat_na_trung` không có đáp án CAB-L01.

Sau tích hợp TODO-1/2/3/4/5/7 trên branch hiện tại, CAB-L01 có 37 cờ; grader bắt buộc precision **96.3%**, recall **100% (26/26)** và **40/40** điểm script. Một cờ nhầm còn lại thuộc cảnh báo GPS không có tọa độ. Kết quả CAB-L01 không đo ground truth cho rule overlap.

## CAB-B01, report và issue nhóm

Report official hiện có 54 dòng/12 cờ OMS cao. Checker chạy từ branch hiện tại có 52 dòng/10 cờ OMS cao. Có hai cờ `thieu_mat_na` cũ không còn phát ở ảnh 33/38, và chi tiết cờ ann=117 ảnh 17 được bổ sung seat suy ra từ hông. Chỉ Tuyền sinh report official; file chính thức chưa bị ghi đè.

Issue cá nhân có 8 dòng, 11 cột UTF-8, 8 mã riêng, evidence path đều tồn tại. Năm lỗi đã xác định: ảnh 3 (seat ann=18), 9 (child/S1), 12 (thiếu belt attribute), 17 (thiếu diagonal S2), 38 (seat ann=246 thực tế S3). Ba mục còn pending: ảnh 19 (mask overlap có thể là vùng khóa dây), 21 (mask có phủ pixel cổ tay nhìn thấy không), 33 (belt state không kiểm được khi hông bị che).

Trang [visual_review.html](../../local/2A202603083/visual_review.html) lưu ảnh gốc, overlay, crop phóng lớn, mã issue và câu hỏi cho 8 cờ OMS cũ, 4 cờ TODO-7 của Tá và hai ca CAB-L01. Cross-review TODO-5/7 ghi tại `local/2A202603083/cross_review_ta.md`; không sửa code của Tá và không tự ghi approval thay Tá.

Draft issue list trong `local/2A202603083/issue_list_draft_all5.csv` có 26 dòng / 26 khóa duy nhất từ bốn CSV có issue thật: Đức 6, Tá 8, Tuyền 4, Quang 8. Tệp Lâm còn là mẫu và đã lọc khỏi nháp. Draft bao phủ 12/12 cờ OMS cao trên report official: 9 đã kết luận, 3 pending (ảnh 19,21,33). Trên checker hiện tại, bao phủ 10/10; 8 có kết luận, 2 pending (19,21). Chưa ghi `ket-qua/issue_list.csv` vì cần Lâm cung cấp issue thật/xác nhận không có finding, Quang trả lời pending và Tuyền tái sinh report khớp code.

## Kiểm thử và hồ sơ

- `python -m pytest -q tests local/2A202603083/tests/test_todo6.py`: **22 passed** (10 repository + 12 TODO-6 fixtures).
- `python -m py_compile src/kiem_cabin.py`: thành công.
- CAB-L01 checker tích hợp: precision 96.3%, recall 100%, 40/40.
- CAB-B01 checker hiện tại: 52 cờ, 10 OMS cao; report official 54 cờ/12 OMS cao còn chờ Tuyền đồng bộ.
- `ta-landmark-pose` chưa xuất hiện trên remote. Code và issue Tá đã có trong latest main; bốn OMS flag được rà bằng ảnh, số liệu pose, mã rule và evidence. Chưa nhận phản hồi/approval chính thức của Tá.
- Ô 5 `local/tu_cham_2A202603083.csv`: điểm để trống cho Quang tự chốt; không đưa lên GitHub. `group_report.md` vẫn cần Tuyền hoàn thiện Ô 4 sau khi report được đồng bộ.

Trạng thái: **NEEDS_HUMAN_REVIEW** vì Quang cần xác nhận ảnh 19, 21, 33. Sau đó cần Đức kiểm chéo TODO-6, Lâm cung cấp issue thật/xác nhận, Tuyền sinh report cuối và nhóm hoàn thiện issue/Ô 4 trước khi chuyển sang **READY_FOR_GROUP_REVIEW**. Chưa **READY_FOR_SUBMISSION**; còn thiếu kết luận 100% OMS mức cao, report khớp code, issue group đủ 5 người, Ô 4 và Quang tự chốt Ô 5.
