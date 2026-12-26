"""Candles: one flame, foot at 0 (put it on top of a wick)."""
import candles_kit as c
from kit import R
def make(k):
    k.lathe([(0.005, 0), (0.04, 0.04), (0.052, 0.09), (0.034, 0.17), (0.004, 0.27)], "caflame", R("Z", 0), segs=14); k.lathe([(0.004, 0.015), (0.024, 0.05), (0.02, 0.1), (0.003, 0.15)], "caflamecore", R("Z", 0), segs=10)
