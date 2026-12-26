"""Raffle: Mum's torch (s21 to s23). Points -Y; origin = the grip."""
from kit import T, R
import raffle_mats  # noqa: F401 (adds the colours)
def make(k):
    X = R("X", 90)
    k.cyl(0.16, 1.05, "rubberblack", X); [k.torus(0.165, 0.025, "ironlight", T(0, 0.38 - i * 0.16, 0) @ X, segs=20) for i in range(5)]
    k.cyl(0.17, 0.35, "tin", T(0, -0.66, 0) @ X, r2=0.3); k.cyl(0.31, 0.2, "tin", T(0, -0.92, 0) @ X); k.cyl(0.25, 0.04, "lensglow", T(0, -1.03, 0) @ X); k.box((0.1, 0.24, 0.07), "signred", T(0, -0.3, 0.17), bevel=0.02)
