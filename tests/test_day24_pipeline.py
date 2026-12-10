"""Small synthetic, temporary fixtures for the Day 24 pipeline's BIN converter."""

import struct
import tempfile
import unittest
from pathlib import Path

import numpy as np
from scripts.day24_pipeline import pcd_bytes
from scripts.review_cuboids import inspect_frame


class PointCloudConversionTests(unittest.TestCase):
    def test_one_synthetic_point_is_written_as_binary_pcd_without_coordinate_change(self):
        with tempfile.TemporaryDirectory() as temporary:
            source = Path(temporary) / "one-point.bin"
            source.write_bytes(struct.pack("<ffff", 1.25, -2.5, 3.75, 10.0))

            pcd = pcd_bytes(source)
            header, body = pcd.split(b"DATA binary\n", 1)

            self.assertIn(b"WIDTH 1\n", header)
            self.assertIn(b"POINTS 1\n", header)
            self.assertEqual(struct.unpack("<fffI", body)[:3], (1.25, -2.5, 3.75))
            self.assertEqual(len(body), 16)


class CuboidReviewTests(unittest.TestCase):
    def test_duplicate_boxes_are_reported_as_review_flags(self):
        first = {"frame": "s99f00", "id": "a", "cls": "Car", "x": 1.0, "y": 2.0,
                 "z": 0.8, "l": 4.5, "w": 1.8, "h": 1.5, "yaw": 0.0, "occluded": False}
        second = dict(first, id="b")

        findings = inspect_frame("s99f00", [first, second], np.empty((0, 4), dtype=np.float32))

        self.assertTrue(any(row["code"] == "DUPLICATE_REVIEW" for row in findings))


if __name__ == "__main__":
    unittest.main()
