"""Preview only, never imported into Studio: the boy's full jar, a townsperson's jar, a loose marble and a tag."""
import random
import mem_jar, luggage_tag
from kit import T, R


def make(k):
    k.preview_alpha = {"jarglass": 0.28}; k.preview_glow = True
    mem_jar.jar(k); mem_jar.marbles(k, mem_jar.slots(), ["memblue"], seed=41)
    M = T(1.75, 0.2, 0)
    s = mem_jar.slots()[:8]; random.Random(5).shuffle(s)
    mem_jar.jar(k, M); mem_jar.marbles(k, s[:5], ["memgold", "memamber", "mempearl"], M, seed=5)
    k.ball(mem_jar.MR, "memblue", T(0.85, -0.75, mem_jar.MR), sub=3)
    luggage_tag.tag(k, T(-1.25, -0.35, 0) @ R("X", -12))
