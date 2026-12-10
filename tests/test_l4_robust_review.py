import unittest

import numpy as np

from scripts.l4_robust_review import fit_ground_plane, local_ground_samples


class RobustGroundReviewTests(unittest.TestCase):
    def test_ransac_recovers_local_sloped_plane_with_outliers(self):
        x, y = np.meshgrid(np.linspace(-2, 2, 7), np.linspace(-2, 2, 7))
        z = -1.7 + 0.04 * x - 0.025 * y
        samples = np.column_stack((x.ravel(), y.ravel(), z.ravel()))
        outliers = np.array([[0.2, 0.1, 0.2], [-0.5, 1.0, -0.4], [1.0, -1.0, 0.6]])
        ground, inliers, slope, rmse = fit_ground_plane(
            np.vstack((samples, outliers)), (0.5, -0.5), seed=3
        )

        self.assertAlmostEqual(ground, -1.6675, places=2)
        self.assertGreaterEqual(inliers, len(samples))
        self.assertLess(slope, 0.06)
        self.assertLess(rmse, 1e-8)

    def test_ransac_refuses_sparse_ground_support(self):
        ground, inliers, slope, rmse = fit_ground_plane(
            np.array([[0.0, 0.0, -1.0], [0.5, 0.0, -1.0], [0.0, 0.5, -1.0]]),
            (0.0, 0.0),
        )

        self.assertIsNone(ground)
        self.assertEqual(inliers, 0)
        self.assertIsNone(slope)
        self.assertIsNone(rmse)

    def test_local_ground_samples_are_spatially_binned_and_outside_box(self):
        points = np.array([
            [1.5, 0.0, -1.5, 1.0], [1.6, 0.1, -1.4, 1.0],
            [1.7, 0.2, -1.6, 1.0], [0.0, 0.0, -2.0, 1.0],
        ])
        box = {"x": 0.0, "y": 0.0, "l": 1.0, "w": 1.0, "yaw": 0.0}

        samples = local_ground_samples(points, box)

        self.assertEqual(len(samples), 1)
        self.assertAlmostEqual(samples[0, 2], -1.57, places=2)


if __name__ == "__main__":
    unittest.main()
