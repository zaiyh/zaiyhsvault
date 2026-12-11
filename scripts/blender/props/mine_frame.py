"""Cave kit: mine support frame, two posts and a cap beam with corner braces, 12 wide x 13 tall. Line tunnels and
walls with it; front faces -Y."""
from kit import T, R


def make(k):
    Wf, Hf = 12.0, 13.0
    for s in (-1, 1):
        k.box((0.9, 0.9, Hf), "darkwood", T(s * Wf / 2, 0, Hf / 2), bevel=0.08)
        k.beam((s * (Wf / 2 - 0.3), -0.1, Hf - 3.0), (s * (Wf / 2 - 3.0), -0.1, Hf - 0.55), 0.55, 0.5, "darkwood", bevel=0.06)
        k.box((1.1, 1.1, 0.35), "metal", T(s * Wf / 2, 0, 0.18), bevel=0.04, seg=2)
        for z in (Hf - 0.5,):
            k.box((0.08, 1.0, 1.0), "metal", T(s * (Wf / 2 - 0.5), -0.5, z), bevel=0.02, seg=2)
            k.nail((s * (Wf / 2 - 0.5), -1.02, z), 0.07)
    k.box((Wf + 2.0, 1.1, 1.0), "darkwood", T(0, 0, Hf + 0.5), bevel=0.08)
