"""Adds the background classmates k0..k11 to cast.json (each with their own outfit, hair, face and bike colour)."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
p = os.path.join(HERE, "cast.json"); cast = json.load(open(p))
for k in [k for k in cast if k.startswith("k") and k[1:].isdigit()]: del cast[k]
SKIN = ["#f0d2b4", "#c98f66", "#8a5a3a", "#e8c6a2", "#4a2c22", "#d7a07c"]
K = [
 ({"kind": "hoodie", "color": "#e84a6a", "strings": "#f2f2ea"}, "messy", "#3a2418", {"color": "#3a4a6a", "style": "jeans", "shoes": "#f2f2ea", "shoeStyle": "sneaker"}, {"backpack": "#3a8ae8"}),
 ({"kind": "jersey", "color": "#2a6ad8", "color2": "#f2f2ea", "number": 9}, "afro", "#17120f", {"color": "#f2f2ea", "style": "shorts", "socks": "#2a6ad8", "shoes": "#1a1a1e", "shoeStyle": "hightop"}, {"helmet": {"color": "#2a6ad8", "stripe": "#f2f2ea"}}),
 ({"kind": "overalls", "color": "#f2d04a", "denim": "#4a6a9a"}, "bob", "#7a3a22", {"color": "#4a6a9a", "style": "plain", "shoes": "#d8343a", "shoeStyle": "sneaker"}, {}),
 ({"kind": "tee", "color": "#4ab86a", "print": "planet", "printColor": "#f2f2ea"}, "buzz", "#17120f", {"color": "#5a5048", "style": "cargo", "shoes": "#3a3a3e", "shoeStyle": "boot"}, {"helmet": {"color": "#4ab86a", "stripe": "#1a1a1e"}}),
 ({"kind": "dress", "color": "#f28ab8", "color2": "#f2f2ea", "sash": "#c84a7a", "pattern": "flowers"}, "ponytail", "#e3cf7a", {"color": "#f0d2b4", "shoes": "#f2f2ea", "shoeStyle": "sandal"}, {"headband": "#f2f2ea"}),
 ({"kind": "puffer", "color": "#e8742a", "trim": "#2a2a2e"}, "locs", "#17120f", {"color": "#2a2a32", "style": "track", "stripe": "#e8742a", "shoes": "#f2f2ea", "shoeStyle": "sneaker"}, {}),
 ({"kind": "stripes", "color": "#f2efe8", "color2": "#2a4a8a"}, "curly", "#c4201a", {"color": "#c8a078", "style": "shorts", "socks": "#f2efe8", "shoes": "#5a3a22", "shoeStyle": "loafer"}, {"satchel": "#a8743a"}),
 ({"kind": "denim", "color": "#5a7aa8", "collar": "#efe4d0", "inner": "#f2d04a"}, "spaceBuns", "#3a2418", {"color": "#2a2a32", "style": "pleated", "stripe": "#c84a4a", "socks": "#f2f2ea", "shoes": "#2a2a2e", "shoeStyle": "loafer"}, {}),
 ({"kind": "raincoat", "color": "#f2c42a", "trim": "#c89a1a", "toggles": "#2a2a2e"}, "bigCurls", "#2a1810", {"color": "#3a4a5a", "style": "jeans", "shoes": "#2a6ad8", "shoeStyle": "wellies"}, {}),
 ({"kind": "sweater", "color": "#3a8a8a", "color2": "#f2e6c8"}, "quiff", "#c9a878", {"color": "#5a4a3a", "style": "plain", "shoes": "#3a2418", "shoeStyle": "boot"}, {"scarf": "#d8343a", "helmet": {"color": "#d8d8dc", "stripe": "#3a8a8a"}}),
 ({"kind": "bomber", "color": "#6a3a8a", "trim": "#f2d04a", "patch": "#f2d04a"}, "braids", "#17120f", {"color": "#2a2a32", "style": "skirt", "socks": "#6a3a8a", "shoes": "#f2f2ea", "shoeStyle": "hightop"}, {}),
 ({"kind": "plaid", "color": "#c84a3a", "color2": "#2a2a2e"}, "cap", "#2a6a4a", {"color": "#4a5a7a", "style": "cargo", "shoes": "#f2f2ea", "shoeStyle": "sneaker"}, {"backpack": "#2a6a4a"}),
]
for i, (torso, hair, hc, legs, gear) in enumerate(K):
    d = {"skin": SKIN[i % len(SKIN)], "hair": {"style": hair, "color": hc}, "outfit": {"torso": torso, "sleeves": {"color": torso["color"]}, "legs": legs}, "face": {"lashes": i % 2 == 0, "brows": ["soft", "thick", "soft", "bushy"][i % 4]}}
    if i % 3 == 1: d["face"]["freckles"] = "#a8643a"
    if torso["kind"] in ("dress", "tee", "jersey"): d["outfit"]["sleeves"] = {"color": torso["color"], "length": 0.32}
    if gear: d["gear"] = gear
    cast[f"k{i}"] = d
json.dump(cast, open(p, "w"), indent=1)
print(len(cast), "characters")
