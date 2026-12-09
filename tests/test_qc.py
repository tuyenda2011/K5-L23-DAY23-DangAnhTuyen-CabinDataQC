"""Tests for the Day 23 grading and viewer regressions."""

import csv
import sys
import tempfile
import unittest
from collections import defaultdict
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import cham_report as grade
import kiem_cabin as qc
import xem


class GradingTest(unittest.TestCase):
    def setUp(self):
        self.truth = [
            {"ma": "a", "phan": "dms", "doi_tuong": "test", "vi_tri": "12-16",
             "loai": "nhan_mat_sai", "la_loi": "1", "mo_ta": "test"},
            {"ma": "b", "phan": "dms", "doi_tuong": "test", "vi_tri": "13-18",
             "loai": "trung_point_id", "la_loi": "1", "mo_ta": "test"},
        ]

    def flag(self, rule, position="14"):
        return {"phan": "dms", "doi_tuong": "test", "vi_tri": position, "quy_tac": rule}

    def test_overlapping_location_does_not_match_other_type(self):
        result = grade.cham([self.flag("unknown")], self.truth)
        self.assertFalse(result[2])
        self.assertEqual(result[5][grade.BAT_BUOC], 1)
        result = grade.cham([self.flag("ear_vs_nhan")], self.truth)
        self.assertEqual(result[4][grade.BAT_BUOC], 1)

    def test_duplicate_and_clip_warning_do_not_increase_recall(self):
        result = grade.cham([self.flag("ear_vs_nhan"), self.flag("ear_vs_nhan"), self.flag("ear_vs_nhan", "")],
                            self.truth)
        self.assertEqual(result[4][grade.BAT_BUOC], 1)
        self.assertEqual(result[5][grade.BAT_BUOC], 1)
        self.assertEqual(result[-1], 1)

    def test_optional_false_positive_does_not_lower_required_precision(self):
        result = grade.cham([self.flag("ear_vs_nhan"), {"phan": "oms", "doi_tuong": "99", "vi_tri": "ann=99", "quy_tac": "ghe_tre_khong_tre"},
                             self.flag("mar_vs_nhan", "99")], self.truth)
        self.assertEqual(result[5][grade.BAT_BUOC], 0)
        self.assertEqual(result[5][grade.DIEM_CONG], 2)

    def test_csv_bom_and_invalid_position(self):
        with tempfile.TemporaryDirectory() as directory:
            file = Path(directory) / "report.csv"
            with file.open("w", encoding="utf-8-sig", newline="") as stream:
                writer = csv.DictWriter(stream, fieldnames=sorted(grade.COT_REPORT))
                writer.writeheader()
                writer.writerow(self.flag("ear_vs_nhan"))
            self.assertEqual(grade.doc_bang(file, grade.COT_REPORT), [self.flag("ear_vs_nhan")])
            file.write_text("phan,doi_tuong,vi_tri,quy_tac\ndms,test,bad,ear_vs_nhan\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "khoảng a-b"):
                grade.doc_bang(file, grade.COT_REPORT)

    def test_report_comparison_ignores_order_and_preserves_counts_and_evidence(self):
        a = {**self.flag("ear_vs_nhan"), "muc": "cao", "bai": "Day 23", "chi_tiet": "a"}
        b = {**a, "vi_tri": "16"}
        self.assertEqual(grade.doi_chieu_report([a, b], [b, a]), (0, 0))
        self.assertEqual(grade.doi_chieu_report([a, b], [a, a]), (1, 1))
        self.assertEqual(grade.doi_chieu_report([a], [{**a, "muc": "tb"}]), (1, 1))

    def test_thresholds_are_closed_at_lower_bound(self):
        for recall, precision, points in ((.85, .75, 40), (.7, .6, 28), (.5, .4, 15), (.499, .399, 0)):
            self.assertEqual(grade.diem_script(recall, precision), points)


class StudentToolsTest(unittest.TestCase):
    def test_missing_age_can_be_reported_alongside_duplicate_seat(self):
        with patch.object(qc, "FLAGS", []):
            qc.oms_bai1_co_ban({"ten_lop": {1: "person"}, "anh": {1: [
                {"id": 1, "category_id": 1, "attributes": {"seat": "S1", "belt": "fastened"}},
                {"id": 2, "category_id": 1, "attributes": {"seat": "S1", "age": "adult", "belt": "fastened"}},
            ]}})
            self.assertEqual({flag["quy_tac"] for flag in qc.FLAGS}, {"thieu_thuoc_tinh", "trung_ghe"})

    def test_todo5_duplicate_points_are_grouped_as_one_range(self):
        diem = {}
        for frame in (40, 41):
            rows = []
            for point_id in range(50):
                rows.append({
                    "clip": "cab_test", "frame": str(frame), "group": "F1",
                    "skeleton": "skeleton_test", "point_id": str(point_id),
                    "x": "100", "y": "100", "occluded": "0", "outside": "0",
                })
            rows.append({**rows[20], "group": "F1"})
            diem[("cab_test", frame)] = rows
        with patch.object(qc, "FLAGS", []):
            qc.todo5_bai3_cau_truc({"diem": diem})
            duplicate = [flag for flag in qc.FLAGS if flag["quy_tac"] == "trung_point_id"]
            self.assertEqual([(flag["doi_tuong"], flag["vi_tri"]) for flag in duplicate],
                             [("cab_test", "40-41")])

    def test_todo7_scope_and_missing_skeleton(self):
        L = {
            "coco": {"annotations": [
                {"id": 1, "category_id": 1, "attributes": {}},
                {"id": 2, "category_id": 1, "attributes": {}},
            ]},
            "ten_lop": {1: "person"},
            "anh": {1: [{"id": 1, "category_id": 1}],
                    2: [{"id": 2, "category_id": 1}]},
            "pose": defaultdict(dict),
        }
        L["pose"][1].update({
            1: {"image_id": "1", "person_ann_id": "1", "point": "1",
                "x": "100", "y": "100", "occluded": "0", "outside": "0", "scope": ""},
            6: {"image_id": "1", "person_ann_id": "1", "point": "6",
                "x": "120", "y": "100", "occluded": "0", "outside": "0", "scope": ""},
            7: {"image_id": "1", "person_ann_id": "1", "point": "7",
                "x": "80", "y": "100", "occluded": "0", "outside": "0", "scope": ""},
            12: {"image_id": "1", "person_ann_id": "1", "point": "12",
                "x": "120", "y": "150", "occluded": "0", "outside": "0", "scope": ""},
            13: {"image_id": "1", "person_ann_id": "1", "point": "13",
                "x": "80", "y": "150", "occluded": "0", "outside": "0", "scope": ""},
        })
        with patch.object(qc, "FLAGS", []):
            qc.todo7_bai4_pose(L)
            rules = {flag["quy_tac"] for flag in qc.FLAGS}
            self.assertIn("pose_thieu_scope", rules)
            self.assertIn("thieu_pose", rules)

    def test_ffmpeg_no_output_is_an_error(self):
        with patch.dict(sys.modules, {"cv2": None}), patch.object(
            xem.subprocess, "run", return_value=SimpleNamespace(returncode=0, stdout=b"", stderr=b"")
        ):
            with self.assertRaisesRegex(ValueError, "Không đọc được frame 9999"):
                xem.doc_frame("test.mp4", 9999)


if __name__ == "__main__":
    unittest.main()
