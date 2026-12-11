"""Shared shapes for the cave kit (faceted low-poly rock, Roblox Rock/Ground materials). Panels are bigger than
their grid spacing (walls 22 wide on a 17 spacing, ceiling and floor 24 on 20), so neighbours overlap and hide seams."""
import random
from mathutils import Vector, noise


def fbm(x, y, seed, octaves=3):
    s, amp, f = 0.0, 1.0, 1.0
    for _ in range(octaves):
        s += amp * noise.noise(Vector((x * f + seed, y * f - seed, seed * 0.37)))
        amp *= 0.5; f *= 2.1
    return s


def lin(a, b, n): return [a + (b - a) * i / n for i in range(n + 1)]


def jitter(u, v, amt, seed):
    return u + amt * noise.noise(Vector((u * 0.9, v * 0.9, seed))), v + amt * noise.noise(Vector((v * 0.9, u * 0.9, seed + 9)))
