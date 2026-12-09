"""kiem_cabin.py — script QC lô cabin, Day 23 · GĐ2 (bản học viên).

Chạy:   python src/kiem_cabin.py lo/CAB-B01 --out report.csv
Chấm thử trên lô luyện:  python src/kiem_cabin.py luyen/CAB-L01 --out r.csv
                         python src/cham_report.py r.csv luyen/dap_an_CAB-L01.csv

Mỗi dòng report là MỘT CÂU HỎI cho người kiểm, chưa phải kết luận (Day 21).
Cột report: phan, doi_tuong, vi_tri, quy_tac, muc, bai, chi_tiet
  phan      : hoso | dms | oms
  doi_tuong : hoso -> tên file / consent_id / person_id / "ma_tran"
              dms  -> mã clip        oms -> image_id
  vi_tri    : dms  -> "start-end" (frame, tính cả hai đầu), để trống nếu cấp clip
              oms  -> "ann=<id>[;<id>...]"
              hoso -> tên cột liên quan: file | ghi_chu | consent_id | split; ô ma trận: "<phu_kien>|<light>"
  muc       : cao | tb | thap

Đã có sẵn (lấy từ script trong video Day 21, 22, 23):
  hoso_danh_tinh_co_ban, hoso_thieu_phieu_co_ban, dms_bang_su_kien, oms_bai1_co_ban
Phần TODO-1 … TODO-7 là phần bắt buộc của Lab. Phần TUỲ CHỌN (+) có điểm cộng.
Được nhờ trợ lý AI viết code, nhưng: quy tắc lấy từ guideline, không để AI đoán;
chạy thử trên dòng sai cố ý và dòng đúng trước khi tin; không dán ảnh mặt vào AI.
"""
import argparse, csv, json, math, os, re, statistics
from collections import Counter, defaultdict

from cabin_chuan import (GIA_TRI, SU_KIEN, SO_FRAME_TOI_THIEU, SKELETON, EAR_DIEM, GHE,
                         THUOC_TINH_PERSON, CAP_POSE, MOC_DAU, NGUONG_POSE_VISIBLE,
                         doc_csv, ear_mat, mar, runs, doc_coco)

FLAGS = []
def flag(phan, doi_tuong, vi_tri, quy_tac, muc, bai, chi_tiet):
    FLAGS.append(dict(phan=phan, doi_tuong=str(doi_tuong), vi_tri=vi_tri, quy_tac=quy_tac,
                      muc=muc, bai=bai, chi_tiet=chi_tiet))

def gop_frame(frames, gap=1):
    """[3,4,5,9,10] -> [[3,5],[9,10]]: gộp frame liền nhau để báo theo đoạn."""
    out = []
    for f in sorted(set(frames)):
        if out and f - out[-1][1] <= gap: out[-1][1] = f
        else: out.append([f, f])
    return out

# =====================================================================
# Nạp lô — đã viết sẵn, không cần sửa
# =====================================================================
def nap_lo(lo):
    L = {}
    hd, dd, od = (os.path.join(lo, x) for x in ("hoso", "dms", "oms"))
    L["manifest"] = doc_csv(os.path.join(hd, "manifest.csv"))
    L["nguoi"] = {r["person_id"]: r for r in doc_csv(os.path.join(hd, "nguoi_tham_gia.csv"))}
    L["phieu"] = {r["consent_id"]: r for r in doc_csv(os.path.join(hd, "phieu_dong_y.csv"))}
    L["chia_tap"] = {r["file"]: r["split"] for r in doc_csv(os.path.join(hd, "chia_tap.csv"))}
    L["kich_ban"] = {r["scenario"]: r for r in doc_csv(os.path.join(hd, "kich_ban.csv"))}
    L["muc_tieu"] = json.load(open(os.path.join(hd, "muc_tieu.json"), encoding="utf-8"))
    # DMS
    L["frames"] = defaultdict(list)                    # clip -> list dòng frames.csv (đã sắp theo frame)
    for r in doc_csv(os.path.join(dd, "frames.csv")):
        L["frames"][r["clip"]].append(r)
    for c in L["frames"]:
        L["frames"][c].sort(key=lambda r: int(r["frame"]))
    L["events"] = defaultdict(list)                    # clip -> list dòng events.csv
    for r in doc_csv(os.path.join(dd, "events.csv")):
        L["events"][r["clip"]].append(r)
    L["diem"] = defaultdict(list)                      # (clip, frame) -> list dòng face_points.csv
    with open(os.path.join(dd, "face_points.csv"), newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            L["diem"][(r["clip"], int(r["frame"]))].append(r)
    # OMS
    L["coco"], L["ten_lop"] = doc_coco(os.path.join(od, "instances_default.json"))
    L["anh"] = defaultdict(list)                       # image_id -> list annotation
    for a in L["coco"]["annotations"]:
        L["anh"][a["image_id"]].append(a)
    L["pose"] = defaultdict(dict)                      # person_ann_id -> {point: dòng pose_points.csv}
    for r in doc_csv(os.path.join(od, "pose_points.csv")):
        L["pose"][int(r["person_ann_id"])][int(r["point"])] = r
    L["vung_ghe"] = json.load(open(os.path.join(od, "so_do_ghe.json"), encoding="utf-8"))["vung"]
    return L

def diem_dung_duoc(L, clip, frame):
    """dict point_id -> (x, y) cho các điểm có toạ độ và không Outside."""
    return {int(p["point_id"]): (float(p["x"]), float(p["y"]))
            for p in L["diem"][(clip, frame)] if p["x"] != "" and p["outside"] == "0"}

# =====================================================================
# ĐÃ CÓ SẴN — bản cơ bản theo video
# =====================================================================
def hoso_danh_tinh_co_ban(L):
    """Video Day 23 · chặng 2: check_danh_tinh.py. Chỉ bắt dạng Ho_Ten và chữ GPS."""
    bt = re.compile(r"[A-Z][a-z]+_[A-Z][a-z]+|GPS|gps")
    for r in L["manifest"]:
        if bt.search(r["file"] + " " + r["ghi_chu"]):
            flag("hoso", r["file"], "file+ghi_chu", "danh_tinh", "cao", "Ô 2", "DANH TINH")

def hoso_thieu_phieu_co_ban(L):
    """Video: ai chưa có mã phiếu thì in THIEU PHIEU. (Bản này còn ngây thơ — xem TODO-1.)"""
    for r in L["manifest"]:
        if not r["consent_id"]:
            flag("hoso", r["file"], "consent_id", "thieu_phieu", "cao", "Ô 2", "THIEU PHIEU")

def dms_bang_su_kien(L):
    """Video Day 21 · chặng 5: check_events.py (đã sửa: nhắm mắt <= 15 frame là quá ngắn)."""
    for clip, evs in L["events"].items():
        for e in evs:
            s, t, ten = int(e["start"]), int(e["end"]), e["event"]
            if t < s:
                flag("dms", clip, f"{t}-{s}", "end_nho_hon_start", "cao", "DMS", f"dòng {e['row']}: end < start")
                continue
            if t - s + 1 < SO_FRAME_TOI_THIEU.get(ten, 1):
                flag("dms", clip, f"{s}-{t}", "su_kien_qua_ngan", "cao", "DMS", f"dòng {e['row']}: {ten} {t-s+1} frame")

def oms_bai1_co_ban(L):
    """Video Day 22 (kiem_oms.py) + Day 23 (check_oms.py đã sửa: chỉ đếm person, trừ 1 người lớn + 1 trẻ)."""
    ten = L["ten_lop"]
    for img, anns in L["anh"].items():
        ghe = defaultdict(list)
        for a in anns:
            if ten[a["category_id"]] != "person":
                continue
            at = a.get("attributes", {})
            thieu = [k for k in ("seat", "age", "belt") if not at.get(k)]
            if thieu:
                flag("oms", img, f"ann={a['id']}", "thieu_thuoc_tinh", "cao", "Bài 1", "THIEU " + ",".join(thieu))
            if at.get("age") == "child" and at.get("seat") == "S1":
                flag("oms", img, f"ann={a['id']}", "tre_ghe_lai", "cao", "Bài 1", "TRE O GHE LAI")
            if at.get("seat"):
                ghe[at["seat"]].append(a)
        for s, ps in ghe.items():
            tuoi = [p.get("attributes", {}).get("age") or "chua_gan" for p in ps]
            if len(ps) > 1 and not (len(ps) == 2 and {"adult", "child"} == set(tuoi)):
                flag("oms", img, "ann=" + ";".join(str(p["id"]) for p in ps), "trung_ghe", "cao", "Bài 1", f"ghế {s}: {tuoi}")

# =====================================================================
# TODO — BẮT BUỘC
# =====================================================================
def todo1_hoso_phieu(L):
    """TODO-1 (Ô 2). Thay hoso_thieu_phieu_co_ban bằng kiểm phiếu thật sự:
    - chỉ clip source=real mới cần phiếu (synthetic không có người thật);
    - consent_id phải có trong phieu_dong_y.csv và đúng person_id của clip;
    - phiếu hợp lệ: đủ 6 ô tick (muc_dich, du_lieu, thoi_han, rut_lai, lien_he, don_vi),
      nguoi_tick = nguoi_tham_gia (tự nguyện), trang_thai khác da_rut.
    Gợi ý: báo theo từng file của manifest, doi_tuong = tên file.
    """
    muc_tick = ("muc_dich", "du_lieu", "thoi_han", "rut_lai", "lien_he", "don_vi")
    for dong in L["manifest"]:
        if dong["source"] != "real":
            continue
        ma = (dong.get("consent_id") or "").strip()
        phieu = L["phieu"].get(ma)
        if not ma:
            quy_tac, chi_tiet = "thieu_phieu", "Clip thật chưa có mã phiếu"
        elif phieu is None:
            quy_tac, chi_tiet = "phieu_khong_ton_tai", f"Không tìm thấy phiếu {ma} trong phieu_dong_y.csv"
        elif not dong.get("person_id") or phieu.get("person_id") != dong["person_id"]:
            quy_tac, chi_tiet = "phieu_sai_nguoi", f"person_id của phiếu {ma} không khớp manifest"
        else:
            loi = [f"{cot} chưa được tick" for cot in muc_tick if phieu.get(cot) != "1"]
            if phieu.get("nguoi_tick") != "nguoi_tham_gia":
                loi.append("nguoi_tick không phải nguoi_tham_gia")
            if phieu.get("trang_thai") != "hieu_luc":
                loi.append(f"trang_thai={phieu.get('trang_thai') or 'trống'}")
            if not loi:
                continue
            quy_tac, chi_tiet = "phieu_khong_hop_le", f"Phiếu {ma}: " + ", ".join(loi)
        flag("hoso", dong["file"], "consent_id", quy_tac, "cao", "Ô 2", chi_tiet)

def todo2_hoso_chia_tap_ma_tran(L):
    """TODO-2 (Ô 1, Ô 3).
    a) chia_tap.csv: synthetic không được nằm ở test; một person_id không được có clip ở cả train và test
       (báo doi_tuong = person_id).
    b) Ma trận phủ: đếm clip THẬT theo (phu_kien của người, light). Phụ kiện lấy từ nguoi_tham_gia.csv
       qua person_id. Ô nào < muc_tieu.json["muc_tieu_moi_o"] -> flag("hoso", "ma_tran", "kinh|ham", "o_thieu", ...).
    """
    tap_theo_nguoi = defaultdict(set)
    so_clip_moi_o = Counter()
    for dong in L["manifest"]:
        ten_file = dong["file"]
        tap = L["chia_tap"].get(ten_file)
        if dong["source"] in {"synth", "synthetic"} and tap == "test":
            flag("hoso", ten_file, "split", "synth_trong_test", "cao", "Ô 3", "Dữ liệu synthetic nằm trong tập test")
        if dong["source"] != "real":
            continue
        ma_nguoi = dong["person_id"]
        if ma_nguoi and tap in {"train", "test"}:
            tap_theo_nguoi[ma_nguoi].add(tap)
        nguoi = L["nguoi"].get(ma_nguoi)
        if nguoi:
            so_clip_moi_o[nguoi["phu_kien"], dong["light"]] += 1

    for ma_nguoi, tap in sorted(tap_theo_nguoi.items()):
        if tap == {"train", "test"}:
            flag("hoso", ma_nguoi, "split", "ro_ri_nguoi", "cao", "Ô 3", "Cùng người có clip trong cả train và test")

    ma_tran = L["muc_tieu"]
    muc_tieu = ma_tran["muc_tieu_moi_o"]
    for phu_kien in ma_tran["hang"]:
        for anh_sang in ma_tran["cot"]:
            so_clip = so_clip_moi_o[phu_kien, anh_sang]
            if so_clip < muc_tieu:
                flag("hoso", "ma_tran", f"{phu_kien}|{anh_sang}", "o_thieu", "tb", "Ô 1",
                     f"Có {so_clip}/{muc_tieu} clip thật, thiếu {muc_tieu - so_clip}")

def todo3_dms_su_kien_vs_frame(L):
    """TODO-3 (DMS). Đối chiếu hai chiều giữa events.csv và nhãn từng frame:
    a) trong một sự kiện eyes_closed không được có frame eye=open; sự kiện yawn/phone phải có
       ít nhất một nửa số frame mouth=yawn / gaze=phone;
    b) đoạn eye=closed liên tục >= 16 frame, mouth=yawn >= 30, gaze=phone >= 30 mà không có
       sự kiện cùng loại phủ ít nhất một nửa -> thiếu sự kiện.
    Hàm runs() trong cabin_chuan trả về các đoạn liên tiếp.
    Sau giờ thực hành, bổ sung nhãn frame ngoài GIA_TRI và hai sự kiện cùng loại chồng nhau.
    Dùng các mã quy tắc trong bảng mã QC để report được chấm đúng loại lỗi.
    """
    all_clips = sorted(set(L["frames"].keys()) | set(L["events"].keys()))

    for clip in all_clips:
        frs = L["frames"].get(clip, [])
        evs = L["events"].get(clip, [])
        frame_map = {int(r["frame"]): r for r in frs}

        # -------------------------------------------------------------
        # 1. Nhãn frame ngoài tập GIA_TRI -> quy_tac: gia_tri_khong_hop_le
        # -------------------------------------------------------------
        for col, valid_vals in GIA_TRI.items():
            bad_frames = [int(r["frame"]) for r in frs if r.get(col) not in valid_vals]
            for s, e in gop_frame(bad_frames):
                bad_labels = sorted({frame_map[f].get(col, "") for f in range(s, e + 1) if f in frame_map})
                flag("dms", clip, f"{s}-{e}", "gia_tri_khong_hop_le", "cao", "DMS",
                     f"cột {col} có nhãn ngoài quy ước: {','.join(bad_labels)}")

        valid_evs = []      # Sự kiện hợp lệ (start <= end và tên nằm trong SU_KIEN)
        coverage_evs = []   # Bao gồm cả sự kiện bị đảo start/end để không báo nhầm thiếu sự kiện

        for ev in evs:
            s, e, ten = int(ev["start"]), int(ev["end"]), ev["event"]
            if ten not in SU_KIEN:
                flag("dms", clip, f"{s}-{e}", "gia_tri_khong_hop_le", "cao", "DMS",
                     f"dòng {ev['row']}: sự kiện ngoài quy ước '{ten}'")
                continue
            coverage_evs.append((min(s, e), max(s, e), ten))
            if e < s:
                continue  # Đã được dms_bang_su_kien bắt với mã end_nho_hon_start
            valid_evs.append((s, e, ten, ev["row"]))

        # -------------------------------------------------------------
        # 2. Hai sự kiện cùng loại chồng nhau -> quy_tac: chong_lan
        # -------------------------------------------------------------
        evs_by_type = defaultdict(list)
        for s, e, ten, row_id in valid_evs:
            evs_by_type[ten].append((s, e, row_id))

        for ten, group in evs_by_type.items():
            group.sort(key=lambda x: (x[0], x[1]))
            for i in range(len(group)):
                for j in range(i + 1, len(group)):
                    s1, e1, r1 = group[i]
                    s2, e2, r2 = group[j]
                    if s2 <= e1:
                        ov_s, ov_e = max(s1, s2), min(e1, e2)
                        flag("dms", clip, f"{ov_s}-{ov_e}", "chong_lan", "cao", "DMS",
                             f"sự kiện {ten} dòng {r1} ({s1}-{e1}) và dòng {r2} ({s2}-{e2}) chồng lấn")

        # -------------------------------------------------------------
        # 3. Sự kiện -> Frame -> quy_tac: su_kien_vs_frame
        # -------------------------------------------------------------
        for s, e, ten, row_id in valid_evs:
            # Bỏ qua sự kiện quá ngắn vì dms_bang_su_kien đã bắt lỗi su_kien_qua_ngan
            if e - s + 1 < SO_FRAME_TOI_THIEU.get(ten, 1):
                continue

            sub_frs = [frame_map[f] for f in range(s, e + 1) if f in frame_map]
            if not sub_frs:
                flag("dms", clip, f"{s}-{e}", "su_kien_vs_frame", "cao", "DMS",
                     f"dòng {row_id}: sự kiện {ten} không có dữ liệu frame")
                continue

            if ten == "eyes_closed":
                open_frs = [int(r["frame"]) for r in sub_frs if r["eye"] == "open"]
                if open_frs:
                    flag("dms", clip, f"{s}-{e}", "su_kien_vs_frame", "cao", "DMS",
                         f"dòng {row_id}: eyes_closed có {len(open_frs)}/{len(sub_frs)} frame eye=open")
            elif ten == "yawn":
                cnt = sum(1 for r in sub_frs if r["mouth"] == "yawn")
                if cnt < len(sub_frs) / 2:
                    flag("dms", clip, f"{s}-{e}", "su_kien_vs_frame", "cao", "DMS",
                         f"dòng {row_id}: yawn chỉ có {cnt}/{len(sub_frs)} frame mouth=yawn (< 50%)")
            elif ten == "phone":
                cnt = sum(1 for r in sub_frs if r["gaze"] == "phone")
                if cnt < len(sub_frs) / 2:
                    flag("dms", clip, f"{s}-{e}", "su_kien_vs_frame", "cao", "DMS",
                         f"dòng {row_id}: phone chỉ có {cnt}/{len(sub_frs)} frame gaze=phone (< 50%)")

        # -------------------------------------------------------------
        # 4. Frame -> Sự kiện -> quy_tac: frame_thieu_su_kien
        # -------------------------------------------------------------
        if not frs:
            continue

        checks = [
            ("eyes_closed", "eye", "closed"),
            ("yawn", "mouth", "yawn"),
            ("phone", "gaze", "phone"),
        ]
        for ten_sk, col, target_val in checks:
            nguong = SO_FRAME_TOI_THIEU[ten_sk]
            bool_seq = [r[col] == target_val for r in frs]
            for idx_s, idx_e in runs(bool_seq):
                f_start = int(frs[idx_s]["frame"])
                f_end = int(frs[idx_e]["frame"])
                do_dai = f_end - f_start + 1
                if do_dai < nguong:
                    continue

                covered = set()
                for es, ee, etype in coverage_evs:
                    if etype == ten_sk:
                        ov_s, ov_e = max(f_start, es), min(f_end, ee)
                        if ov_s <= ov_e:
                            covered.update(range(ov_s, ov_e + 1))

                if len(covered) < do_dai / 2:
                    flag("dms", clip, f"{f_start}-{f_end}", "frame_thieu_su_kien", "cao", "DMS",
                         f"đoạn {col}={target_val} dài {do_dai} frame thiếu sự kiện {ten_sk} (phủ {len(covered)}/{do_dai})")

def todo4_dms_ear(L):
    """TODO-4 (DMS × Bài 3). EAR đối chiếu nhãn eye — NGƯỠNG THEO TỪNG CLIP.
    - EAR mỗi mắt: ear_mat(diem, "mattrai") / ear_mat(diem, "matphai") (6 trên 8 điểm, xem cabin_chuan).
    - Mức "mắt mở" của clip = trung vị EAR ở các frame eye=open của chính clip đó.
    - Cờ đoạn >= 5 frame: eye=open mà EAR < 45% mức mở (mỗi mắt xét riêng).
    Đừng dùng một ngưỡng chung 0,2 cho mọi người: thử rồi xem clip đeo kính trong lô luyện.
    Mỗi cờ là câu hỏi: nhãn sai (mắt nhắm thật) hay điểm Bài 3 sai (lóa kính)? -> mở video.
    """
    for clip, frames in L["frames"].items():
        ears = {mat: {} for mat in EAR_DIEM}
        for r in frames:
            if r["eye"] != "open":
                continue
            frame = int(r["frame"])
            # Không sửa L; điểm Outside/thiếu tọa độ không dùng để tính EAR.
            diem = {}
            for p in L["diem"].get((clip, frame), []):
                if p["outside"] != "0" or p["x"] == "" or p["y"] == "":
                    continue
                x, y = float(p["x"]), float(p["y"])
                if math.isfinite(x) and math.isfinite(y):
                    diem[int(p["point_id"])] = (x, y)
            for mat in EAR_DIEM:
                value = ear_mat(diem, mat)
                if value is not None and math.isfinite(value):
                    ears[mat][frame] = value

        # Hai mắt cùng nghi vấn trên đúng một đoạn chỉ sinh một cờ.
        doan = defaultdict(list)
        for mat, values in ears.items():
            if not values:
                continue
            muc_mo = statistics.median(values.values())
            if muc_mo <= 0:
                continue
            nguong = 0.45 * muc_mo
            bat_thuong = [f for f, value in values.items() if value < nguong]
            # Gộp bằng số frame thật: frame thiếu điểm hoặc không open sẽ ngắt đoạn.
            for start, end in gop_frame(bat_thuong):
                if end - start + 1 >= 5:
                    doan[(start, end)].append(
                        f"{mat}: mức mở={muc_mo:.4f}, ngưỡng={nguong:.4f}"
                    )
        for (start, end), details in sorted(doan.items()):
            flag("dms", clip, f"{start}-{end}", "ear_vs_nhan", "tb", "DMS × Bài 3",
                 "; ".join(details) + "; eye=open nhưng EAR thấp >=5 frame; "
                 "mở video phân biệt nhãn mắt sai hay điểm mặt sai")

def todo5_bai3_cau_truc(L):
    """TODO-5 (Bài 3, Facial Landmark 50). Với mỗi (clip, frame):
    - Point ID lặp trong group; skeleton thiếu hẳn (mọi điểm của skeleton không có dòng nào);
    - điểm vừa occluded=1 vừa outside=1;
    - trái/phải THEO ẢNH: trung bình x của mattrai (14–21) phải nhỏ hơn matphai (22–29);
      longmaytrai (0–4) nhỏ hơn longmayphai (5–9).
    Gộp các frame liền nhau bằng gop_frame() để báo theo đoạn.
    """
    duplicate_frames = defaultdict(set)
    missing_frames = defaultdict(set)
    invalid_frames = defaultdict(set)
    inverted_frames = defaultdict(set)

    for clip, frame in sorted(L["diem"]):
        rows = L["diem"][(clip, frame)]
        if not rows:
            continue

        groups = defaultdict(list)
        skeletons = defaultdict(list)
        for r in rows:
            groups[r["group"]].append(r)
            skeletons[r["skeleton"]].append(r)

        for group, group_rows in groups.items():
            ids = [int(r["point_id"]) for r in group_rows]
            if len(ids) != len(set(ids)):
                duplicate_frames[clip].add(frame)

        for skeleton in SKELETON:
            if not skeletons.get(skeleton):
                missing_frames[clip].add(frame)

        for r in rows:
            if r["occluded"] == "1" and r["outside"] == "1":
                invalid_frames[clip].add(frame)

        left_eye = [float(r["x"]) for r in rows if int(r["point_id"]) in SKELETON["mattrai"]
                    and r["x"] != "" and r["outside"] == "0"]
        right_eye = [float(r["x"]) for r in rows if int(r["point_id"]) in SKELETON["matphai"]
                     and r["x"] != "" and r["outside"] == "0"]
        left_brow = [float(r["x"]) for r in rows if int(r["point_id"]) in SKELETON["longmaytrai"]
                     and r["x"] != "" and r["outside"] == "0"]
        right_brow = [float(r["x"]) for r in rows if int(r["point_id"]) in SKELETON["longmayphai"]
                      and r["x"] != "" and r["outside"] == "0"]
        eyes_inverted = bool(left_eye and right_eye and not (statistics.mean(left_eye) < statistics.mean(right_eye)))
        brows_inverted = bool(left_brow and right_brow and not (statistics.mean(left_brow) < statistics.mean(right_brow)))
        if eyes_inverted or brows_inverted:
            inverted_frames[clip].add(frame)

    for clip, frames in duplicate_frames.items():
        for s, t in gop_frame(sorted(frames)):
            flag("dms", clip, f"{s}-{t}", "trung_point_id", "cao", "Bài 3",
                 "Point ID lặp trong group")

    for clip, frames in missing_frames.items():
        for s, t in gop_frame(sorted(frames)):
            flag("dms", clip, f"{s}-{t}", "thieu_skeleton", "cao", "Bài 3",
                 "skeleton thiếu hẳn")

    for clip, frames in invalid_frames.items():
        for s, t in gop_frame(sorted(frames)):
            flag("dms", clip, f"{s}-{t}", "occ_va_out", "cao", "Bài 3",
                 "điểm vừa Occluded vừa Outside")

    for clip, frames in inverted_frames.items():
        for s, t in gop_frame(sorted(frames)):
            flag("dms", clip, f"{s}-{t}", "dao_trai_phai", "cao", "Bài 3",
                 "trung bình x trái/phải hoặc lông mày trái/phải bị đảo theo ảnh")

def todo6_bai2_mat_na(L):
    """TODO-6 (Bài 2, mặt nạ dây an toàn; category 'seatbelt', attributes part/seat).
    - person belt=fastened mà ghế đó không có mặt nạ part=diagonal;
    - cổ tay (pose 10, 11) Visible nằm trong mặt nạ dây chéo -> mặt nạ phủ tay (chỉ tô pixel nhìn thấy);
    - hai mặt nạ trùng nhau > 30% diện tích mặt nạ nhỏ hơn.
    Gợi ý: vẽ polygon ra ảnh nhị phân bằng PIL.ImageDraw.polygon rồi so pixel (numpy).
    """
    # Imports are local so this assignment stays inside TODO-6 and uses only
    # dependencies already declared by the repository.
    import math
    import numpy as np
    from PIL import Image, ImageDraw

    coco = L["coco"]
    ten = L["ten_lop"]
    anh_info = {int(x["id"]): x for x in coco.get("images", [])}
    annotations = defaultdict(list)
    for ann in coco.get("annotations", []):
        annotations[int(ann["image_id"])].append(ann)

    def tao_mask(ann, image_id):
        """Rasterize valid COCO polygon components at the source image size."""
        info = anh_info.get(image_id)
        if not info:
            return None
        width, height = int(info.get("width", 0)), int(info.get("height", 0))
        if width <= 0 or height <= 0:
            return None
        segmentation = ann.get("segmentation")
        if not isinstance(segmentation, list):
            return None
        mask = Image.new("1", (width, height), 0)
        draw = ImageDraw.Draw(mask)
        painted = False
        for polygon in segmentation:
            if not isinstance(polygon, (list, tuple)) or len(polygon) < 6 or len(polygon) % 2:
                continue
            try:
                coords = [float(value) for value in polygon]
            except (TypeError, ValueError):
                continue
            if not all(math.isfinite(value) for value in coords):
                continue
            draw.polygon(list(zip(coords[::2], coords[1::2])), fill=1)
            painted = True
        if not painted:
            return None
        pixels = np.asarray(mask, dtype=bool)
        area = int(np.count_nonzero(pixels))
        return pixels, area

    def diem_trong_mask(mask, area, x, y):
        # Coordinates are continuous image coordinates; the containing pixel
        # is floor(x), floor(y). Never clamp an out-of-image point into a mask.
        if not math.isfinite(x) or not math.isfinite(y):
            return False
        height, width = mask.shape
        if x < 0 or y < 0 or x >= width or y >= height or area == 0:
            return False
        return bool(mask[int(y), int(x)])

    # Cache masks once per annotation; both wrist checks and pair comparisons
    # then use identical rasterization and pixel-area semantics.
    masks = {}
    for image_id in sorted(annotations):
        for ann in sorted(annotations[image_id], key=lambda item: int(item["id"])):
            if ten.get(ann.get("category_id")) == "seatbelt":
                masks[(image_id, int(ann["id"]))] = tao_mask(ann, image_id)

    for image_id in sorted(annotations):
        anns = sorted(annotations[image_id], key=lambda item: int(item["id"]))
        belts = [a for a in anns if ten.get(a.get("category_id")) == "seatbelt"]
        diagonal_by_seat = defaultdict(list)
        for belt in belts:
            at = belt.get("attributes") or {}
            if at.get("part") == "diagonal" and at.get("seat"):
                diagonal_by_seat[at["seat"]].append(belt)

        # Rule 1: only compare a labeled, fastened person with a diagonal
        # belt labeled for that same seat in this same image. When both hip
        # points are visible, the seat map and hip midpoint are stronger
        # evidence of the occupied seat than a conflicting seat attribute.
        # If an occluded person has no visible hip points, their belt state
        # cannot be checked from this image, so do not infer a missing belt.
        for person in (a for a in anns if ten.get(a.get("category_id")) == "person"):
            at = person.get("attributes") or {}
            attributed_seat = at.get("seat")
            if at.get("belt") != "fastened" or not attributed_seat:
                continue
            pose = L.get("pose", {}).get(int(person["id"]), {})
            hips = [pose.get(point_id) for point_id in (12, 13)]
            hips_visible = all(
                point and point.get("x") not in (None, "") and point.get("y") not in (None, "")
                and str(point.get("occluded", "")) == "0"
                and str(point.get("outside", "")) == "0"
                for point in hips
            )
            if at.get("occluded") is True and not hips_visible:
                continue
            seat = attributed_seat
            if hips_visible:
                try:
                    hip_x = (float(hips[0]["x"]) + float(hips[1]["x"])) / 2
                    hip_y = (float(hips[0]["y"]) + float(hips[1]["y"])) / 2
                    for mapped_seat, box in L.get("vung_ghe", {}).items():
                        x1, y1, x2, y2 = map(float, box)
                        if x1 <= hip_x <= x2 and y1 <= hip_y <= y2:
                            seat = mapped_seat
                            break
                except (TypeError, ValueError, KeyError):
                    pass
            if not diagonal_by_seat.get(seat):
                flag("oms", image_id, f"ann={person['id']}", "thieu_mat_na", "cao", "Bài 2",
                     f"person ann={person['id']} seat={seat} (attribute={attributed_seat}) belt=fastened; không có seatbelt part=diagonal cùng image_id={image_id}, seat={seat}")

        # Rule 2: a Visible wrist point inside a same-seat diagonal mask is a
        # review candidate. Emit one flag per person, listing relevant belts
        # and point IDs, even when both wrists/masks meet the condition.
        for person in (a for a in anns if ten.get(a.get("category_id")) == "person"):
            seat = (person.get("attributes") or {}).get("seat")
            if not seat:
                continue
            pose = L.get("pose", {}).get(int(person["id"]), {})
            related_belts, related_points = set(), set()
            for belt in diagonal_by_seat.get(seat, []):
                cached = masks.get((image_id, int(belt["id"])))
                if not cached:
                    continue
                mask, area = cached
                if area == 0:
                    continue
                for point_id in (10, 11):
                    point = pose.get(point_id)
                    if not point or point.get("x") in (None, "") or point.get("y") in (None, ""):
                        continue
                    if str(point.get("occluded", "")) != "0" or str(point.get("outside", "")) != "0":
                        continue
                    try:
                        x, y = float(point["x"]), float(point["y"])
                    except (TypeError, ValueError):
                        continue
                    if diem_trong_mask(mask, area, x, y):
                        related_belts.add(int(belt["id"]))
                        related_points.add(point_id)
            if related_points:
                ids = sorted({int(person["id"])} | related_belts)
                vi_tri = "ann=" + ";".join(str(value) for value in ids)
                flag("oms", image_id, vi_tri, "mat_na_phu_tay", "cao", "Bài 2",
                     f"person ann={person['id']} seat={seat}; diagonal seatbelt ann={','.join(map(str, sorted(related_belts)))}; Visible pose point(s) {','.join(map(str, sorted(related_points)))} nằm trong mask pixel; ứng viên QC, cần đối chiếu ảnh gốc")

        # Rule 3: compare each unordered seatbelt pair in the same image,
        # regardless of seat or part, using intersection / smaller mask area.
        for index, first in enumerate(belts):
            mask_a = masks.get((image_id, int(first["id"])))
            if not mask_a or mask_a[1] == 0:
                continue
            for second in belts[index + 1:]:
                mask_b = masks.get((image_id, int(second["id"])))
                if not mask_b or mask_b[1] == 0:
                    continue
                intersection = int(np.count_nonzero(mask_a[0] & mask_b[0]))
                smaller = min(mask_a[1], mask_b[1])
                if intersection * 10 > smaller * 3:
                    ratio = intersection / smaller
                    ann_ids = sorted((int(first["id"]), int(second["id"])))
                    flag("oms", image_id, "ann=" + ";".join(map(str, ann_ids)), "mat_na_trung", "cao", "Bài 2",
                         f"seatbelt ann={ann_ids[0]} và ann={ann_ids[1]}; intersection_area={intersection}px; min(mask_area)={smaller}px; overlap_ratio={ratio:.6f} (>0.30)")

def todo7_bai4_pose(L):
    """TODO-7 (Bài 4, pose 17 điểm, L = trái ảnh = số lẻ).
    - person không có skeleton nào;
    - điểm vừa occluded=1 vừa outside=1;
    - dưới 6 điểm Visible mà scope khác UNCERTAIN_SCOPE (khi còn mốc đầu 1–5);
    - L/R theo ảnh: x(7) < x(6) và x(13) < x(12). KHÔNG kiểm cổ tay: khoanh tay là hợp lệ.
    """
    persons = {int(a["id"]) for a in L["coco"]["annotations"]
               if L["ten_lop"][a["category_id"]] == "person"}
    person_to_rows = defaultdict(list)
    for person_id, points in L["pose"].items():
        person_to_rows[person_id].extend(points.values())

    for person_id in sorted(persons):
        rows = person_to_rows.get(person_id, [])
        image_ids = {int(r["image_id"]) for r in rows}
        if not rows:
            for image_id in sorted(L["anh"]):
                if any(int(a["id"]) == person_id for a in L["anh"][image_id]):
                    flag("oms", image_id, f"ann={person_id}", "thieu_pose", "cao", "Bài 4",
                         "person không có pose/skeleton")
            continue

        for image_id in sorted(image_ids):
            image_rows = [r for r in rows if int(r["image_id"]) == image_id]

            if any(r["occluded"] == "1" and r["outside"] == "1" for r in image_rows):
                flag("oms", image_id, f"ann={person_id}", "pose_occ_out", "cao", "Bài 4",
                     "pose có điểm vừa Occluded vừa Outside")

            visible = sum(1 for r in image_rows
                          if r["x"] != "" and r["y"] != "" and r["occluded"] == "0" and r["outside"] == "0")
            scopes = {r["scope"].strip() for r in image_rows if r["scope"].strip()}
            uncertain = "UNCERTAIN_SCOPE" in scopes
            if visible < NGUONG_POSE_VISIBLE and not uncertain:
                flag("oms", image_id, f"ann={person_id}", "pose_thieu_scope", "cao", "Bài 4",
                     f"chỉ {visible}/{len(image_rows)} điểm Visible nhưng không ghi UNCERTAIN_SCOPE")

            by_point = {int(r["point"]): r for r in image_rows}
            if all(p in by_point for p in (6, 7, 12, 13)):
                r6, r7, r12, r13 = (by_point[p] for p in (6, 7, 12, 13))
                valid = all(r["x"] != "" and r["outside"] == "0" for r in (r6, r7, r12, r13))
                if valid:
                    shoulder_inverted = not (float(r7["x"]) < float(r6["x"]))
                    hip_inverted = not (float(r13["x"]) < float(r12["x"]))
                    if shoulder_inverted or hip_inverted:
                        flag("oms", image_id, f"ann={person_id}", "pose_dao_lr", "cao", "Bài 4",
                             "tọa độ vai/hông không theo trái ảnh (số lẻ) / phải ảnh (số chẵn)")

# =====================================================================
# TUỲ CHỌN (+)
# =====================================================================
def tuychon_danh_tinh_nang_cao(L):
    """(+) Bắt cả 'tran.thi.binh_...' (họ phổ biến, chữ thường), toạ độ không có chữ GPS,
    biển số kiểu 30A-512.34. Và đừng cờ 'GPS tắt' — không có toạ độ thì không lộ vị trí."""
    pass

def tuychon_dms_mar_kich_ban(L):
    """(+) MAR (môi trong 42/46, 44/48) cao >= 10 frame mà mouth không phải yawn; số sự kiện
    theo kich_ban.csv (cột su_kien_ky_vong) khác số sự kiện đã gán -> cờ cấp clip (vi_tri trống)."""
    pass

def tuychon_oms_nang_cao(L):
    """(+) seat theo hông (trung điểm pose 12–13 nằm trong vùng ghế nào, so_do_ghe.json);
    belt=fastened mà hai vai không Visible; person nằm trong box child_seat nhưng khác seat;
    child_seat không có trẻ -> ứng viên 'ghế trống hay thiếu nhãn trẻ' (mức thấp, phải mở ảnh)."""
    pass

def tuychon_bai3_vi_tri(L):
    """(+) điểm ngoài hộp mặt; skeleton nhảy > 10% bề rộng mặt giữa hai frame;
    thứ tự dọc mắt < mũi < miệng (mức thấp: mặt ngửa với camera táp-lô là hợp lệ)."""
    pass

# =====================================================================
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("lo"); ap.add_argument("--out", default="report.csv")
    a = ap.parse_args()
    L = nap_lo(a.lo)
    for fn in (hoso_danh_tinh_co_ban, dms_bang_su_kien, oms_bai1_co_ban,
               todo1_hoso_phieu, todo2_hoso_chia_tap_ma_tran, todo3_dms_su_kien_vs_frame, todo4_dms_ear,
               todo5_bai3_cau_truc, todo6_bai2_mat_na, todo7_bai4_pose,
               tuychon_danh_tinh_nang_cao, tuychon_dms_mar_kich_ban, tuychon_oms_nang_cao, tuychon_bai3_vi_tri):
        fn(L)
    with open(a.out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["phan", "doi_tuong", "vi_tri", "quy_tac", "muc", "bai", "chi_tiet"])
        w.writeheader(); w.writerows(FLAGS)
    c = Counter((x["phan"], x["quy_tac"]) for x in FLAGS)
    print(f"{len(FLAGS)} cờ -> {a.out}")
    for (p, q), n in sorted(c.items()):
        print(f"  {p:5s} {q:22s} {n}")

if __name__ == "__main__":
    main()
