"""6 bảng kiểm toán abstract arXiv:2612.46832 (chỉ số trong abstract)."""
from fractions import Fraction

from g140outflow_lab import (
    hi_width, hi_midpoint, srcb_share_max, energy_ratio_min,
    asymmetry_min, crossing_years, pc_per_myr, peclet,
    diffusion_for_peclet_one, delta_chi2_threshold, significance_gain,
)

print("Bảng 1 — Kênh H I và vận tốc advection")
print(f"  H I: -15..-10 km/s, rộng {hi_width()} km/s, trung điểm "
      f"{float(hi_midpoint()):.1f} km/s")
print(f"  advection 20 km/s = {20 / hi_width()}x bề rộng kênh, "
      f"{float(Fraction(20) / abs(hi_midpoint())):.1f}x |trung điểm| "
      f"(khác trục: vận tốc xuyên tâm vs hướng SrcB->SrcA trên trời)")

print("Bảng 2 — Phân bổ năng lượng cosmic-ray tiêm vào")
print(f"  SrcA >90% -> SrcB <{float(srcb_share_max()) * 100:.0f}%, "
      f"tỉ số >{energy_ratio_min()}:1, bất đối xứng "
      f"(A-B)/(A+B) >{float(asymmetry_min()) * 100:.0f}%")
for share in (Fraction(9, 10), Fraction(19, 20), Fraction(99, 100)):
    print(f"  nếu SrcA = {float(share) * 100:.0f}%: tỉ số "
          f"{float(share / (1 - share)):.0f}:1 (abstract chỉ cho cận dưới)")

print("Bảng 3 — Thời gian advection 20 km/s theo khoảng cách (minh họa)")
print(f"  20 km/s = {pc_per_myr():.2f} pc/Myr")
for d in (1, 10, 50, 100, 500):
    print(f"  {d:>3} pc: {crossing_years(d):,.0f} năm "
          f"({crossing_years(d) / 1e6:.2f} Myr) — khoảng cách SrcA-SrcB "
          f"không in trong abstract")

print("Bảng 4 — Số Péclet Pe=vL/D (D không in trong abstract, minh họa)")
for d in (1e28, 1e27, 1e26):
    row = "  ".join(f"L={L}pc: Pe={peclet(L, d):.3f}" for L in (10, 50, 100))
    print(f"  D={d:.0e} cm2/s: {row}")
print(f"  Pe=1 ở L=100 pc cần D <= {diffusion_for_peclet_one(100):.2e} cm2/s "
      f"(ức chế ~{1e28 / diffusion_for_peclet_one(100):.0f}x so với 1e28)")

print("Bảng 5 — 'Cải thiện đáng kể' cần Δχ² bao nhiêu (mô hình lồng nhau)")
for k in (1, 2, 3):
    print(f"  +{k} tham số: 95% cần Δχ²>{delta_chi2_threshold(k, 0.95):.2f}, "
          f"99% >{delta_chi2_threshold(k, 0.99):.2f}, "
          f"99,9% >{delta_chi2_threshold(k, 0.999):.2f} "
          f"— abstract không in Δχ² nào")

print("Bảng 6 — 17 năm Fermi-LAT: lợi ích thống kê biên")
for old in (10, 12, 15):
    print(f"  so với {old} năm: độ ý nghĩa x{significance_gain(17, old):.3f} "
          f"(căn bậc hai thời gian phơi sáng, nếu hệ thống không trội)")
