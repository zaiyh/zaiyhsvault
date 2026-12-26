"""Raffle's own colours (2026-12-26). The ticket is the only orange thing in town, so nothing here is orange.
Not a prop: imported by the raffle_* modules."""
from kit import MAT_DEFS, ROBLOX, _flat
for n, m, c in (("wicker", "Wood", (170, 142, 106)), ("wickerdark", "Wood", (116, 92, 66)), ("rfloaf", "SmoothPlastic", (190, 152, 104)),
                ("rfloaftop", "SmoothPlastic", (150, 112, 74)), ("leekwhite", "SmoothPlastic", (232, 236, 208)), ("leekgreen", "SmoothPlastic", (92, 128, 74)),
                ("iron", "Metal", (44, 46, 52)), ("ironlight", "Metal", (96, 100, 108)), ("poststone", "Slate", (138, 134, 126)), ("postcap", "Slate", (166, 162, 152)),
                ("signcream", "SmoothPlastic", (238, 230, 206)), ("signgreen", "SmoothPlastic", (38, 74, 58)), ("signred", "SmoothPlastic", (164, 40, 40)),
                ("rfwhite", "SmoothPlastic", (244, 242, 234)), ("rfwood", "Wood", (140, 116, 92)), ("rfwooddark", "Wood", (88, 68, 54)),
                ("casebrown", "Leather", (112, 82, 62)), ("casestrap", "Leather", (74, 46, 30)), ("rfbrass", "Metal", (196, 156, 72)),
                ("tin", "Metal", (176, 182, 188)), ("enamel", "SmoothPlastic", (78, 118, 142)), ("gasblue", "SmoothPlastic", (54, 92, 150)), ("flame", "Neon", (110, 170, 255)),
                ("lensglow", "Neon", (255, 244, 206)), ("rubberblack", "SmoothPlastic", (34, 34, 38)), ("canopy", "Fabric", (72, 80, 96)), ("canopydark", "Fabric", (54, 60, 74)),
                ("slipper", "Fabric", (142, 96, 104)), ("slipperfur", "Fabric", (232, 222, 206)), ("chairpaint", "Wood", (108, 142, 132)), ("shade", "Fabric", (240, 214, 160)),
                ("hatblack", "Fabric", (30, 30, 36)), ("hatband", "Fabric", (150, 36, 44)), ("mugwhite", "SmoothPlastic", (236, 234, 226)), ("tea", "SmoothPlastic", (132, 78, 40))):
    MAT_DEFS[n] = _flat(tuple((v / 255) ** 2.2 * 0.92 for v in c), tuple((v / 255) ** 2.2 for v in c), 5); ROBLOX[n] = (m, c)


def tag(k, part, n0):
    for p in k.pieces[n0:]: p["part"] = part
