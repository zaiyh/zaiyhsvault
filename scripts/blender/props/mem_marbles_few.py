"""Five memory marbles on the floor of a memory jar (three warm colours). Sits inside mem_jar at the same origin; all Neon."""
import random
import mem_jar

GOLD = ["memgold", "memamber", "mempearl"]


def make(k):
    s = mem_jar.slots()[:8]; random.Random(5).shuffle(s)
    mem_jar.marbles(k, s[:5], GOLD, seed=5)
