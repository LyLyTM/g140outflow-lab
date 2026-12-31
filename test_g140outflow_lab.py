import unittest
from fractions import Fraction

from g140outflow_lab import (
    YEARS_FERMI, COMPONENTS, ADVECTION_KM_S, SRCA_ENERGY_SHARE_MIN,
    hi_width, hi_midpoint, srcb_share_max, energy_ratio_min,
    asymmetry_min, crossing_years, pc_per_myr, peclet,
    diffusion_for_peclet_one, delta_chi2_threshold, significance_gain,
)


class TestG140Outflow(unittest.TestCase):
    def test_counts(self):
        self.assertEqual((YEARS_FERMI, COMPONENTS), (17, 2))

    def test_hi_band(self):
        self.assertEqual(hi_width(), Fraction(5))
        self.assertEqual(hi_midpoint(), Fraction(-25, 2))

    def test_advection_vs_hi_width(self):
        self.assertEqual(ADVECTION_KM_S / hi_width(), Fraction(4))

    def test_advection_vs_hi_midpoint(self):
        self.assertEqual(ADVECTION_KM_S / abs(hi_midpoint()), Fraction(8, 5))

    def test_srcb_share(self):
        self.assertEqual(srcb_share_max(), Fraction(1, 10))

    def test_energy_ratio(self):
        self.assertEqual(energy_ratio_min(), Fraction(9))

    def test_asymmetry(self):
        self.assertEqual(asymmetry_min(), Fraction(4, 5))

    def test_share_is_lower_bound(self):
        # ">90%": 95% cho tỉ số 19, 99% cho 99 — cận dưới không phải giá trị
        for share, ratio in ((Fraction(19, 20), 19), (Fraction(99, 100), 99)):
            self.assertEqual(share / (1 - share), ratio)
        self.assertGreater(Fraction(19, 20), SRCA_ENERGY_SHARE_MIN)

    def test_crossing_one_pc(self):
        self.assertAlmostEqual(crossing_years(1), 48890, delta=5)

    def test_crossing_scales_linearly(self):
        self.assertAlmostEqual(crossing_years(100), 100 * crossing_years(1))

    def test_pc_per_myr(self):
        self.assertAlmostEqual(pc_per_myr(), 20.45, delta=0.01)

    def test_peclet_galactic_diffusion(self):
        # D=1e28 cm2/s minh họa: Pe ở 100 pc chỉ ~0,062
        self.assertAlmostEqual(peclet(100, 1e28), 0.0617, delta=0.0005)

    def test_peclet_suppressed_diffusion(self):
        self.assertAlmostEqual(peclet(100, 1e26), 6.17, delta=0.01)

    def test_diffusion_for_peclet_one(self):
        d = diffusion_for_peclet_one(100)
        self.assertAlmostEqual(d, 6.17e26, delta=0.01e26)
        self.assertAlmostEqual(peclet(100, d), 1.0)

    def test_delta_chi2_thresholds(self):
        self.assertEqual(delta_chi2_threshold(2, 0.95), 5.991)
        self.assertGreater(delta_chi2_threshold(2, 0.99),
                           delta_chi2_threshold(1, 0.99))

    def test_significance_gain(self):
        self.assertAlmostEqual(significance_gain(17, 10), 1.304, delta=0.001)
        self.assertAlmostEqual(significance_gain(17, 15), 1.065, delta=0.001)


if __name__ == "__main__":
    unittest.main()
