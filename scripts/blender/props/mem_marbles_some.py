"""Twelve memory marbles: a full bottom layer and four on top (three warm colours). Sits inside mem_jar at the same origin; all Neon."""
import random
import mem_jar

GOLD = ["memgold", "memamber", "mempearl"]


def make(k):
    s = mem_jar.slots(); top = s[8:15]; random.Random(9).shuffle(top)
    mem_jar.marbles(k, s[:8] + top[:4], GOLD, seed=9)
