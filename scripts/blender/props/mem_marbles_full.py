"""A memory jar filled to within one marble of the lid: 34 marbles, one colour (the boy's, dark blue). Sits inside mem_jar at the same origin; all Neon."""
import random
import mem_jar

GOLD = ["memgold", "memamber", "mempearl"]


def make(k):
    mem_jar.marbles(k, mem_jar.slots(), ["memblue"], seed=41)
