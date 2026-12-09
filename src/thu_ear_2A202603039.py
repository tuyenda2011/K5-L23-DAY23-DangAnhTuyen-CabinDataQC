"""Thử riêng TODO-4 với 5 ca sai và 5 ca hợp lệ; không thay dữ liệu lab."""
import argparse
import copy
import csv
from pathlib import Path

import kiem_cabin as qc


def tao_clip(trai, phai=None, nhan=None, frames=None):
    phai = trai if phai is None else phai
    nhan = ['open'] * len(trai) if nhan is None else nhan
    frames = list(range(len(trai))) if frames is None else frames
    data = {'frames': {'thu_ear': []}, 'diem': {}}
    for frame, left, right, label in zip(frames, trai, phai, nhan):
        data['frames']['thu_ear'].append({'frame': str(frame), 'eye': label})
        points = []
        for mat, value in [('mattrai', left), ('matphai', right)]:
            if value is None:
                continue
            cfg = qc.EAR_DIEM[mat]
            xy = {cfg['khoe'][0]: (0, 0), cfg['khoe'][1]: (10, 0)}
            for i, (upper, lower) in enumerate(cfg['cap']):
                xy[upper] = (3 + 4 * i, -5 * value)
                xy[lower] = (3 + 4 * i, 5 * value)
            points.extend({'point_id': str(p), 'x': str(x), 'y': str(y),
                           'outside': '0', 'occluded': '0'} for p, (x, y) in xy.items())
        data['diem'][('thu_ear', frame)] = points
    return data


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', default='ket-qua/thu_ear_2A202603039.csv')
    args = parser.parse_args()
    mo = [0.3] * 20
    cases = [
        ('S1', 'sai', 'Hai mắt EAR=0.05 trong đúng 5 frame, nhãn open', tao_clip(mo + [0.05] * 5), ['20-24']),
        ('S2', 'sai', 'Chỉ mắt trái EAR thấp trong 6 frame', tao_clip(mo + [0.05] * 6, [0.3] * 26), ['20-25']),
        ('S3', 'sai', 'Chỉ mắt phải EAR thấp trong 6 frame', tao_clip([0.3] * 26, mo + [0.05] * 6), ['20-25']),
        ('S4', 'sai', 'Đoạn thấp 5 frame nằm đầu clip', tao_clip([0.05] * 5 + mo), ['0-4']),
        ('S5', 'sai', 'Số frame thật bắt đầu từ 100', tao_clip(mo + [0.05] * 5, frames=list(range(100, 125))), ['120-124']),
        ('D1', 'dung', 'EAR mở thấp ổn định 0.12, mô phỏng clip kính', tao_clip([0.12] * 25), []),
        ('D2', 'dung', 'EAR thấp chỉ 4 frame', tao_clip(mo + [0.05] * 4), []),
        ('D3', 'dung', 'EAR thấp nhưng nhãn đã là closed', tao_clip(mo + [0.05] * 5, nhan=['open'] * 20 + ['closed'] * 5), []),
        ('D4', 'dung', 'Frame thiếu điểm ngắt hai đoạn thấp dài 3 frame', tao_clip(mo + [0.05] * 3 + [None] + [0.05] * 3), []),
        ('D5', 'dung', 'Thiếu số frame ngắt đoạn thấp', tao_clip(mo + [0.05] * 6, frames=list(range(23)) + [24, 25, 26]), []),
    ]
    rows = []
    saved_flags = qc.FLAGS[:]
    try:
        for ma, nhom, mota, data, expected in cases:
            before = copy.deepcopy(data)
            qc.FLAGS.clear()
            qc.todo4_dms_ear(data)
            actual = [r['vi_tri'] for r in qc.FLAGS]
            assert actual == expected, (ma, actual, expected)
            assert data == before, ma + ': dữ liệu thử bị thay đổi'
            assert all(r['quy_tac'] == 'ear_vs_nhan' for r in qc.FLAGS)
            rows.append(dict(ma_ca=ma, nhom=nhom, mo_ta=mota, so_co_ky_vong=len(expected),
                             so_co_thuc_te=len(actual), vi_tri=';'.join(actual), ket_qua='dat'))
    finally:
        qc.FLAGS[:] = saved_flags
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open('w', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator='\n')
        writer.writeheader(); writer.writerows(rows)
    print(f"10/10 ca đạt: 5 ca sai tạo 5 cờ; 5 ca đúng tạo 0 cờ -> {out}")


if __name__ == '__main__':
    main()
