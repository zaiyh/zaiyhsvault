"""Cast for "knights" (Sir Theo of Swimbag). usage: python3 projects/knights/make_cast.py -> cast.json and the sheets
sheet_main.json (Theo and Bruno, visor up/down, muddy), sheet_court.json, sheet_folk.json, sheet_horses.json."""
import copy, json, os
HERE = os.path.dirname(os.path.abspath(__file__))
L = lambda color, style="plain", shoes="#3a2418", shoeStyle="boot", **kw: {"color": color, "style": style, "shoes": shoes, "shoeStyle": shoeStyle, **kw}
STEEL, DARK, GOLD = "#b4b9c2", "#4a4e58", "#d8a838"
TEAL, PINK = "#16b8c6", "#ff5aa8"   # Theo's colours: turquoise swim gear (and Biscuit's blanket), the pink noodle is a prop
cast = {
  # narrator: a kid on his way to swimming lessons, in plate armour three sizes too big over turquoise swim shorts and
  # pink flip-flops, his turquoise swimming bag across his chest. Helm too big, sunk low and crooked, visor up
  "theo": {"skin": "#e8bb94", "hair": {"style": "messy", "color": "#5a3420"},
           "outfit": {"torso": {"kind": "plain", "color": "#8a8e96"}, "sleeves": {"color": "#8a8e96"},
                      "legs": L(TEAL, "shorts", PINK, "sandal", length=0.4)},
           "gear": {"armour": {"color": STEEL, "trim": "#b88a3a", "legs": False, "oversize": True},
                    "knightHelmet": {"color": STEEL, "visor": "open", "oversize": True}, "satchel": TEAL},
           "face": {"freckles": "#c07a50", "brows": "soft", "iris": "#4a7a3a"}},
  # Sir Bruno the Unbeaten: blackened plate, a red surcoat with a gold chevron, a huge red and black plume, black beard
  "bruno": {"skin": "#c08a62", "hair": {"style": "buzz", "color": "#1c1414"},
            "outfit": {"torso": {"kind": "plain", "color": "#3a3c44"}, "sleeves": {"color": "#3a3c44"}, "legs": L("#3a3c44", "plain", "#2a2a30")},
            "gear": {"armour": {"color": DARK, "trim": GOLD, "surcoat": {"color": "#b8202a", "color2": GOLD, "pattern": "chevron"}},
                     "knightHelmet": {"color": DARK, "visor": "open", "plume": "#d42a2a", "plume2": "#1c1a1e", "trim": GOLD},
                     "beard": {"style": "full", "color": "#1c1414"}},
            "face": {"brows": "bushy", "iris": "#2a1a10"}},
  # the king: purple tunic, royal-blue cape lined white, crown, chain of office, white beard
  "king": {"skin": "#f0c8a0", "hair": {"style": "long", "color": "#e8e4dc"},
           "outfit": {"torso": {"kind": "tunic", "color": "#7a2a9a", "trim": GOLD, "belt": "#3a2418"}, "sleeves": {"color": "#7a2a9a", "cuff": GOLD},
                      "legs": L("#4a2a5a", "plain", "#3a2418")},
           "gear": {"cape": {"color": "#2a3a9a", "lining": "#f4f0e8", "clasp": GOLD}, "beard": {"style": "full", "color": "#eeeae2"}},
           "jewelry": {"crown": {"color": "#e8b830", "gem": "#d0202a", "points": 5}, "necklace": {"color": GOLD, "pendant": "#2a6ad0", "heavy": True}},
           "face": {"brows": "bushy", "nose": "curve"}},
  # the herald and the trumpeter in the king's livery (blue and gold)
  "herald": {"skin": "#d7a07c", "hair": {"style": "bob", "color": "#c8642a"},
             "outfit": {"torso": {"kind": "tunic", "color": "#2a4aa8", "trim": GOLD, "belt": "#e0b030"}, "sleeves": {"color": "#e0b030"},
                        "legs": L("#e0b030", "plain", "#5a3a22")},
             "gear": {"heraldCap": {"color": "#2a4aa8", "feather": "#f4f0e8"}}, "face": {"brows": "thick", "nose": "curve"}},
  "trumpeter": {"skin": "#8a5a3a", "hair": {"style": "buzz", "color": "#1a1210"},
                "outfit": {"torso": {"kind": "tunic", "color": "#e0b030", "trim": "#2a4aa8", "belt": "#3a2418"}, "sleeves": {"color": "#2a4aa8"},
                           "legs": L("#2a4aa8", "plain", "#3a2418")},
                "gear": {"heraldCap": {"color": "#e0b030", "feather": "#2a4aa8"}}, "face": {"brows": "soft"}},
  # Bruno's squire, in Bruno's colours
  "squire": {"skin": "#f0d2b4", "hair": {"style": "bob", "color": "#6a4022"},
             "outfit": {"torso": {"kind": "tunic", "color": "#1c1a1e", "trim": "#b8202a", "belt": "#5a3a22"}, "sleeves": {"color": "#b8202a"},
                        "legs": L("#1c1a1e", "plain", "#3a2418")},
             "face": {"freckles": "#c88a5a", "brows": "soft"}},
  # folk in the stands, at the snack table and by the pig pen
  "lady": {"skin": "#f0d2b4", "hair": {"style": "crownBraid", "color": "#e3c878"},
           "outfit": {"torso": {"kind": "dress", "color": "#2f8a5a", "color2": "#e8d8a0", "sash": GOLD}, "sleeves": {"color": "#2f8a5a"},
                      "legs": L("#2f8a5a", "skirt", "#3a2418", "flat")},
           "jewelry": {"necklace": {"color": GOLD, "pendant": "#2a6ad0"}, "earrings": GOLD}, "face": {"lashes": True, "brows": "soft"}},
  "piewife": {"skin": "#c98f66", "hair": {"style": "bun", "color": "#3a2418"},
              "outfit": {"torso": {"kind": "dress", "color": "#a8503a", "color2": "#f2e8d8"}, "sleeves": {"color": "#a8503a", "length": 0.6},
                         "legs": L("#a8503a", "skirt", "#3a2418", "flat")},
              "gear": {"apron": "#f2ece0", "headband": "#f2ece0"}, "face": {"lashes": True, "brows": "soft", "nose": "button"}},
  "farmer": {"skin": "#d7a07c", "hair": {"style": "messy", "color": "#8a6a4a"},
             "outfit": {"torso": {"kind": "tunic", "color": "#6a7a3a", "trim": "#4a3a22", "belt": "#3a2418"}, "sleeves": {"color": "#6a7a3a"},
                        "legs": L("#5a4a3a", "plain", "#3a2418")},
             "gear": {"strawHat": {"color": "#d8b870", "band": "#6a3a22"}, "beard": {"style": "stubble", "color": "#6a4a2a"}}, "face": {"brows": "bushy"}},
  # Bruno's warhorse ("the size of a bus"): black, red and gold caparison to match him, steel face plate
  "thunder": {"species": "horse", "coat": "#221e22", "mane": "#0e0c0e", "muzzle": "#2e2a2e", "bridle": "#b8202a",
              "saddle": {"color": "#3a2418", "blanket": "#b8202a"}, "size": 1.7,
              "caparison": {"color": "#b8202a", "color2": GOLD, "pattern": "chevron", "chanfron": DARK}},
  # Biscuit: Theo's tubby golden pony with a flaxen mane, a white blaze and a turquoise blanket
  "biscuit": {"species": "horse", "coat": "#c8883e", "mane": "#f2e0a8", "muzzle": "#a86a30", "blaze": "#f6f2e8", "bridle": "#5a3a22",
              "saddle": {"color": "#6a4022", "blanket": TEAL}, "size": 0.62, "pony": True},
  # the pigs in the pen
  "pig": {"species": "pig", "skin": "#f2a6a8", "mud": "#6a4a2e"},
  "pigspot": {"species": "pig", "skin": "#f4c0b8", "spots": "#4a3434", "mud": "#6a4a2e", "size": 1.1},
  "piglet": {"species": "pig", "skin": "#f8b4b4", "size": 0.55},
}
# visor down: Theo's helmet slams shut ("Mmmf!"); Bruno charging
cast["theoshut"] = copy.deepcopy(cast["theo"]); cast["theoshut"]["gear"]["knightHelmet"]["visor"] = "closed"
cast["brunoshut"] = copy.deepcopy(cast["bruno"]); cast["brunoshut"]["gear"]["knightHelmet"]["visor"] = "closed"
# out of the pig pen: mud over the surcoat and a mud splat on the chest
cast["brunomud"] = copy.deepcopy(cast["bruno"])
cast["brunomud"]["gear"]["armour"]["surcoat"] = {"color": "#6a4a2e", "color2": "#8a5a2a", "pattern": "chevron"}
cast["brunomud"]["gear"]["knightHelmet"]["plume"] = "#5a3a22"
cast["brunomud"].setdefault("jewelry", {})["splat"] = "#5a3a20"
json.dump(cast, open(os.path.join(HERE, "cast.json"), "w"), indent=1)
for name, keys in (("sheet_main", ["theo", "theoshut", "bruno", "brunoshut", "brunomud"]),
                   ("sheet_court", ["king", "herald", "trumpeter", "squire", "pigspot"]),
                   ("sheet_folk", ["lady", "piewife", "farmer", "pig", "piglet"]),
                   ("sheet_horses", ["biscuit", "theo", "thunder"])):
    props = {"cast": {k: cast[k] for k in keys}}
    if name == "sheet_horses": props["spacing"] = 11   # Thunder is 9 studs long: room to turn
    json.dump({"program": "sheet.cast", "props": props}, open(os.path.join(HERE, name + ".json"), "w"))
# portraits at eye level (sheet.portrait) for the faces under the helms
json.dump({"program": "sheet.portrait", "props": {"cast": {k: cast[k] for k in ["theo", "theoshut", "bruno", "king", "herald"]}}},
          open(os.path.join(HERE, "sheet_portrait.json"), "w"))
print("cast:", len(cast), "characters")
