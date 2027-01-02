"""Hollow set pieces get their true collision shape (see solid.luau). Run after building a set: solid.py SET_CHAPEL ^RIB$ ^LECTERN_$"""
import sys; from pathlib import Path
V = Path(__file__).resolve().parents[3]; sys.path[:0] = [str(V / "library/mesh"), str(V / "scripts/roblox")]; from push import find
s = find("f-class"); s.timeout = 100; print(s.luau(Path(__file__).with_name("solid.luau").read_text(encoding="utf8").replace("@SET@", sys.argv[1]).replace("@NAMES@", ", ".join(f'"{n}"' for n in sys.argv[2:])))); s.close()
