"""Prints every shot's start time (s) for a word-timed Shots.lua (shot(word_index, "NAME ...")): t0 = WT[w+1] - 0.12.
usage: python scripts/shot_times.py projects/<name>/studio/Shots.lua projects/<name>/studio/NBWords.lua"""
import re, sys
shots, words = sys.argv[1:3]
wt = [float(x) for x in re.findall(r"[-\d.]+", open(words, encoding="utf8").read().split("{", 1)[1])]
for w, name in re.findall(r'^shot\((\d+), "([^"]+)"', open(shots, encoding="utf8").read(), re.M):
    print(f"{max(0, wt[int(w)] - 0.12):7.2f}  {name}")
