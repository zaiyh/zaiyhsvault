"""Candles: the wooden step the boy stands on, 1.2 high (s1-s3, s15-s17, s20-s28, s35-s36). Origin = middle of its foot."""
from kit import T, R
def make(k):
    for i in range(3): k.box((1.9, .46, .12), "wood", T(0, -.49 + i * .49, 1.14), bevel=.03)
    for s in (-1, 1): k.box((.12, 1.3, 1.08), "wood", T(s * .78, 0, .54), bevel=.03); k.box((.14, .5, .26), "darkwood", T(s * .78, 0, .80), bevel=.03)
    k.box((1.5, .12, .22), "darkwood", T(0, .5, .45), bevel=.03); k.box((1.5, .12, .22), "darkwood", T(0, -.5, .45), bevel=.03)
