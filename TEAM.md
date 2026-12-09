# Nhóm Day 23 · Cabin Data QC

- Tên nhóm: Đặng Anh Tuyền
- Khóa/lớp: K5 · L23
- URL fork: https://github.com/tuyenda2011/K5-L23-DAY23-DangAnhTuyen-CabinDataQC

| MSSV | Họ và tên | Phần việc | Người kiểm chéo |
| --- | --- | --- | --- |
| 2A202603178 | Nguyễn Cao Ngọc Đức | TODO-1, TODO-2: phiếu đồng ý, chia tập và ma trận phủ | Trần Thọ Lâm |
| 2A202603025 | Trần Thọ Lâm | TODO-3: đối chiếu sự kiện và nhãn frame DMS | Đặng Anh Tuyền |
| 2A202603039 | Đặng Anh Tuyền | TODO-4: EAR theo clip; tích hợp script, chạy grader và tổng hợp Ô 4 | Lê Trung Tá |
| 2A202603213 | Lê Trung Tá | TODO-5, TODO-7: cấu trúc điểm mặt và pose | Nguyễn Thanh Quang |
| 2A202603083 | Nguyễn Thanh Quang | TODO-6: mặt nạ dây an toàn; rà OMS cơ bản và tổng hợp issue list | Nguyễn Cao Ngọc Đức |

| Việc | Người phụ trách | Bằng chứng |
| --- | --- | --- |
| Setup và tích hợp script | Đặng Anh Tuyền | Script chạy được trên CAB-L01 và CAB-B01; kết quả precision/recall trước và sau |
| Đối chiếu cờ DMS, OMS và hồ sơ | Cả 5 thành viên theo phần được giao | Issue riêng, bằng chứng và người kiểm chéo; Quang gom bản cuối |
| Tổng hợp Ô 4 và quyết định lô | Đặng Anh Tuyền, cả nhóm thống nhất quyết định | report/team/group_report.md, dẫn mã issue và số liệu report cuối |
| Soát fork và hồ sơ nộp | Nguyễn Thanh Quang, Đặng Anh Tuyền | Đủ tệp, report tái tạo được, mỗi người có báo cáo cá nhân |

## Tệp và phạm vi công việc từng người

Tất cả hàm TODO nằm trong `src/kiem_cabin.py`. Cả nhóm dùng một nhánh `main`; mỗi người làm trên bản clone riêng và chỉ sửa hàm được giao. Không format lại toàn bộ tệp. Chỉ Tuyền sửa `main()`, import và hàm dùng chung, rồi ghép lần lượt từng phần bàn giao.

### Quy ước đã chốt để làm song song

1. Mỗi người dùng một bản clone riêng trên máy mình và làm trên `main`. Cập nhật bản chung trước khi bắt đầu khi thư mục làm việc sạch. Có thể viết code song song; Tuyền nhận và ghép từng phần vào bản tổng hợp. Không cùng sửa trong một thư mục làm việc.
2. Giữ nguyên tên hàm và chữ ký `(L)`; đọc dữ liệu từ `L`, phát cờ qua `flag(...)` theo `docs/ma-quy-tac.md`. Không sửa dữ liệu trong `L`, không xóa/reset `FLAGS` trong hàm TODO vì sẽ ảnh hưởng checker khác.
3. Trong `src/kiem_cabin.py`, Đức chỉ sửa thân TODO-1/2; Lâm chỉ sửa thân TODO-3; Tuyền sửa thân TODO-4 và phần dùng chung; Tá chỉ sửa thân TODO-5/7; Quang chỉ sửa thân TODO-6. Không tự sửa TODO của người khác, checker có sẵn hoặc phần tùy chọn.
4. Hàm phụ nhỏ đặt bên trong hàm TODO của mình. Nếu cần import mới, helper dùng chung, thư viện mới hoặc sửa checker có sẵn, ghi rõ yêu cầu khi bàn giao để Tuyền xử lý; không tự sửa import, `requirements.txt`, `src/cabin_chuan.py`, `flag()`, `nap_lo()` hoặc `main()`. Lỗi phát hiện ở phần người khác thì báo chủ phần và người tích hợp.
5. Không sửa `lo/`, `luyen/`, đáp án, guideline và tệp mẫu trong `mau/`. Không đổi mã quy tắc hoặc cấu trúc report để làm tăng điểm grader. Quy tắc nâng cao chỉ triển khai sau khi phân công bổ sung trong TEAM.md.
6. Kết quả chạy thử ghi vào `local/<MSSV>/` (tạo thư mục trước khi chạy), không ghi đè `ket-qua/report_CAB-B01.csv`. Chỉ Tuyền sinh report chính thức; Quang tổng hợp `ket-qua/issue_list.csv`, Tuyền rà và hoàn thiện bản nộp; Đức bàn giao nội dung prompt phần hồ sơ, Tuyền tổng hợp `ket-qua/prompt_ai.md` cùng kết quả thử EAR. Mỗi người chỉ sửa báo cáo cá nhân, issue riêng và thư mục bằng chứng mang MSSV mình.
7. Trước commit, xem `git diff` và `git status --short`; chỉ stage tệp thuộc phạm vi được giao. Không commit môi trường ảo, cache, khóa API hoặc Ô 5. Không force-push. Chỉ Tuyền push code tổng hợp lên main của fork chung.
8. Bàn giao đúng hàm được giao hoặc bản diff/patch, kèm kết quả chạy lô luyện, ca thử và yêu cầu tích hợp còn thiếu. Không chép đè toàn bộ kiem_cabin.py từ máy cá nhân vì có thể mất code người khác. Người kiểm chéo phản hồi; Tuyền ghép lần lượt từng phần vào main, kiểm diff và chạy lại checker sau mỗi lượt.
9. Sau khi chốt report cuối, nếu cần sửa code phải báo Tuyền để mở lượt tích hợp mới; Tuyền sinh lại report, Quang rà lại issue và Tuyền cập nhật Ô 4. Không dùng số liệu của phiên bản script cũ để nộp.

Ví dụ chạy thử trên bản clone cá nhân (thay MSSV của mình):

```powershell
New-Item -ItemType Directory -Force local/2A202603178
python src/kiem_cabin.py luyen/CAB-L01 --out local/2A202603178/r_luyen.csv
python src/cham_report.py local/2A202603178/r_luyen.csv luyen/dap_an_CAB-L01.csv
```

Khi các TODO khác chưa hoàn thành, điểm tổng trên bản clone cá nhân chưa đại diện cho cả nhóm; bàn giao rõ các cờ thuộc quy tắc mình phụ trách. Mục tiêu precision/recall chung được kiểm lại sau khi tích hợp đủ.

| Thành viên (cùng dùng main) | Phạm vi code | Tệp bàn giao riêng |
| --- | --- | --- |
| Đức | `todo1_hoso_phieu`, `todo2_hoso_chia_tap_ma_tran` | `ket-qua/issue_2A202603178.csv`; `ket-qua/prompt_ai.md`; `report/team/2A202603178_NguyenCaoNgocDuc.md` |
| Lâm | `todo3_dms_su_kien_vs_frame` | `ket-qua/issue_2A202603025.csv`; `report/team/2A202603025_TranThoLam.md` |
| Tuyền | `todo4_dms_ear`; tích hợp và quản lý `main()` | `ket-qua/issue_2A202603039.csv`; `ket-qua/report_CAB-B01.csv`; `report/team/group_report.md`; `report/team/2A202603039_DangAnhTuyen.md`; `TEAM.md` |
| Tá | `todo5_bai3_cau_truc`, `todo7_bai4_pose` | `ket-qua/issue_2A202603213.csv`; `report/team/2A202603213_LeTrungTa.md` |
| Quang | `todo6_bai2_mat_na`; rà cờ từ `oms_bai1_co_ban` | `ket-qua/issue_2A202603083.csv`; `ket-qua/issue_list.csv` tổng hợp; `report/team/2A202603083_NguyenThanhQuang.md` |

### Nội dung bàn giao

- Đức: kiểm phiếu chỉ cho nguồn real, mã phiếu và person_id, sáu ô tick, người tick, trạng thái rút; kiểm synthetic trong test, rò rỉ người giữa train/test và thiếu ô ma trận. Bản tích hợp đã bỏ lời gọi `hoso_thieu_phieu_co_ban` trong `main()`. Bộ thử EAR của nhóm được ghi riêng trong `ket-qua/prompt_ai.md` và tệp kết quả đi kèm.
- Lâm: kiểm hai chiều sự kiện/frame, thiếu sự kiện, nhãn ngoài quy ước và sự kiện cùng loại chồng nhau. Mở video tại frame/đoạn bị cờ để kết luận.
- Tuyền: tính mức EAR mở riêng từng clip, phát hiện đoạn bất thường và xem video để phân biệt nhãn mắt sai với điểm mặt sai. Tích hợp code, chạy grader lô luyện và sinh report CAB-B01 cuối.
- Tá: kiểm ID điểm lặp, thiếu skeleton, occluded/outside, trái/phải theo ảnh; kiểm pose thiếu skeleton, scope và số điểm Visible. Không dùng cổ tay khoanh chéo để kết luận đảo trái/phải.
- Quang: kiểm thiếu dây chéo khi fastened, mặt nạ phủ cổ tay Visible, mặt nạ trùng; rà cờ OMS cơ bản. Phối hợp Tá xác nhận đủ toàn bộ cờ OMS mức cao, sau đó gom issue và rà trùng.

## Quy ước issue và bằng chứng

- Mỗi người dùng cấu trúc cột của `mau/issue_list.csv` cho tệp issue riêng; xác nhận ít nhất 4 cờ thuộc phần mình. Nếu phần được giao không đủ cờ thì nhận thêm cờ từ phần khác sau khi thống nhất với người phụ trách.
- Tổng cuối phải có ít nhất 20 cờ riêng biệt và toàn bộ cờ OMS mức `cao` do script cuối tạo, kể cả khi vượt 20. Tá và Quang chia rõ từng cờ OMS để tránh kiểm trùng.
- DMS/OMS: lưu ảnh bằng chứng vào `ket-qua/issue/<MSSV>/` nếu có, ghi đường dẫn tương đối hoặc tọa độ. Hồ sơ: ghi tên bảng, khóa dòng và tên cột.
- Mỗi issue ghi kết luận lỗi thật hoặc hợp lệ, điều khoản guideline, người xử lý và việc cần làm. Không sửa dữ liệu đầu vào, không đánh nhãn lại bộ dữ liệu.
- Người kiểm chéo đọc code và kiểm lại bằng chứng của người được phân công trước khi tích hợp.

## Thứ tự hoàn tất và nộp

1. Mỗi người đọc `src/cabin_chuan.py`, `docs/ma-quy-tac.md` và guideline liên quan; hoàn thành phần code trên lô luyện, bàn giao hàm hoặc bản diff/patch và kết quả thử.
2. Tuyền tích hợp lần lượt, kiểm lô luyện với mục tiêu recall bắt buộc ≥80%, precision bắt buộc ≥70%, rồi chạy `python src/kiem_cabin.py lo/CAB-B01 --out ket-qua/report_CAB-B01.csv`.
3. Cả nhóm xác nhận cờ của report cuối; Quang gom `ket-qua/issue_list.csv`. Nếu script thay đổi, sinh lại report và đối chiếu lại issue.
4. Tuyền tổng hợp Ô 4: phạm vi máy quét, cách kiểm tay/chọn mẫu, giới hạn, rủi ro và quyết định Release/Hold/Rework kèm mã issue; cả nhóm rà và thống nhất.
5. Mỗi người viết báo cáo cá nhân theo `mau/bao_cao_ca_nhan.md`; điền `local/tu_cham_<MSSV>.csv` từ `mau/tu_cham.csv`. Ô 5 nộp riêng trên LMS, không đưa lên Git.
6. Tuyền và Quang soát hồ sơ, commit/push lên fork public. Mỗi thành viên tự nộp URL fork và Ô 5 bằng tài khoản LMS cá nhân đúng hạn trong `SUBMISSION.md`.

## Trạng thái hồ sơ ngày 09/12/2026

Code bắt buộc đã tích hợp trên main. Report CAB-B01 hiện có 54 cờ; issue tổng chọn 31 cờ, gồm đủ 12 cờ OMS mức cao. Ô 4 ghi quyết định Hold dựa trên bằng chứng hiện có. Prompt EAR và kết quả 5 ca sai/5 ca đúng được bổ sung vào hồ sơ nộp.

Hồ sơ TODO-3 của Lâm đã bổ sung đủ 7 cờ và ảnh mẫu. Bản tổng giữ 31 dòng, liên kết thêm 2 cờ cùng nguyên nhân trong bảng đối chiếu. Theo xác nhận của người tổng hợp Đặng Anh Tuyền ngày 09/12/2026, cả nhóm đã hoàn tất kiểm chéo theo phân công và thống nhất Hold. Mỗi thành viên tự nộp URL fork và Ô 5 trên LMS; việc nộp LMS được theo dõi riêng.
