"""Kiểm toán số học chính xác abstract arXiv:2612.46832.

Li, Giacinti, Su, Li & Li, Outflow-Driven Cosmic-Ray Transport in
the Massive-Star-Forming Complex G140 (nộp 29/12/2026). Chỉ đọc
abstract chính thức; lab không chạy mô hình vận chuyển gốc.
Tỉ lệ dùng Fraction; đổi đơn vị vật lý dùng hằng số nêu rõ.
"""
from fractions import Fraction
import math

YEARS_FERMI = 17
COMPONENTS = 2                      # SrcA, SrcB
HI_V_LO = Fraction(-15)             # km/s
HI_V_HI = Fraction(-10)             # km/s
ADVECTION_KM_S = Fraction(20)       # km/s, SrcB -> SrcA
SRCA_ENERGY_SHARE_MIN = Fraction(9, 10)   # ">90%" là cận dưới nghiêm ngặt

PC_KM = 3.085677581e13
PC_CM = 3.085677581e18
YEAR_S = 365.25 * 86400


def hi_width() -> Fraction:
    return HI_V_HI - HI_V_LO        # 5 km/s


def hi_midpoint() -> Fraction:
    return (HI_V_LO + HI_V_HI) / 2  # -25/2 km/s


def srcb_share_max() -> Fraction:
    """Cận trên (không đạt) cho phần năng lượng còn lại phía SrcB."""
    return 1 - SRCA_ENERGY_SHARE_MIN


def energy_ratio_min() -> Fraction:
    """Tỉ số năng lượng SrcA/SrcB tối thiểu suy từ >90%/<10%."""
    return SRCA_ENERGY_SHARE_MIN / srcb_share_max()   # 9


def asymmetry_min() -> Fraction:
    """(A-B)/(A+B) tối thiểu khi A chiếm >90%."""
    return 2 * SRCA_ENERGY_SHARE_MIN - 1              # 4/5


def crossing_years(distance_pc: float, velocity_km_s: float = 20.0) -> float:
    """Thời gian advection đi hết distance_pc ở velocity cho trước."""
    return distance_pc * PC_KM / velocity_km_s / YEAR_S


def pc_per_myr(velocity_km_s: float = 20.0) -> float:
    return velocity_km_s * YEAR_S * 1e6 / PC_KM


def peclet(length_pc: float, diffusion_cm2_s: float,
           velocity_km_s: float = 20.0) -> float:
    """Pe = vL/D: >1 advection thắng khuếch tán ở thang L (minh họa)."""
    return velocity_km_s * 1e5 * length_pc * PC_CM / diffusion_cm2_s


def diffusion_for_peclet_one(length_pc: float,
                             velocity_km_s: float = 20.0) -> float:
    """D tối đa để Pe=1 ở thang length_pc (minh họa)."""
    return velocity_km_s * 1e5 * length_pc * PC_CM


def delta_chi2_threshold(extra_params: int, level: float) -> float:
    """Ngưỡng Δχ² cho mô hình lồng nhau, 1-3 tham số thêm (bảng chuẩn)."""
    table = {1: {0.95: 3.841, 0.99: 6.635, 0.999: 10.828},
             2: {0.95: 5.991, 0.99: 9.210, 0.999: 13.816},
             3: {0.95: 7.815, 0.99: 11.345, 0.999: 16.266}}
    return table[extra_params][level]


def significance_gain(years_new: float, years_old: float) -> float:
    """Độ ý nghĩa thống kê tăng theo căn bậc hai thời gian phơi sáng."""
    return math.sqrt(years_new / years_old)
