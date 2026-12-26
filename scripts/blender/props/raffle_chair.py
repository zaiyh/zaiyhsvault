"""Raffle: the kitchen chair he climbs on, which drifts into the gable next morning (s19 to s22, s25). Seat 1.9 up; back at +Y."""
from kit import T, R
import raffle_mats  # noqa: F401 (adds the colours)
def make(k):
    k.box((1.9, 1.8, 0.2), "rfwood", T(0, 0, 1.9), bevel=0.07)
    for s in (-1, 1):
        k.beam((s * 0.86, -0.8, 0), (s * 0.72, -0.68, 1.82), 0.22, 0.22, "chairpaint"); k.beam((s * 0.84, 0.92, 0), (s * 0.76, 0.76, 1.82), 0.22, 0.22, "chairpaint")
        k.beam((s * 0.76, 0.76, 1.9), (s * 0.82, 1.06, 4.0), 0.2, 0.2, "chairpaint"); k.beam((s * 0.8, -0.74, 0.7), (s * 0.8, 0.84, 0.7), 0.12, 0.14, "chairpaint")
    k.beam((-0.78, 0.05, 0.7), (0.78, 0.05, 0.7), 0.12, 0.14, "chairpaint"); k.box((1.95, 0.18, 0.5), "chairpaint", T(0, 1.07, 3.9) @ R("X", -8), bevel=0.07); k.box((1.6, 0.12, 0.22), "chairpaint", T(0, 0.86, 2.6) @ R("X", -8))
    for i in range(4): x = -0.48 + i * 0.32; k.rod((x, 0.85, 2.6), (x, 1.04, 3.7), 0.06, "chairpaint", segs=12)
