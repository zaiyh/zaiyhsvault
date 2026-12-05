"""Cast for "sheriff" (I BECAME A WILD WEST SHERIFF...). usage: python3 projects/sheriff/make_cast.py -> cast.json,
sheet_main.json (me, bart, sheriff, horse) and sheet_support.json (the gang and two townsfolk)."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
L = lambda color, style="plain", shoes="#2a2a2e", shoeStyle="boot", **kw: {"color": color, "style": style, "shoes": shoes, "shoeStyle": shoeStyle, **kw}
cast = {
  # narrator: a modern 12-year-old, lime hoodie and hightops (the only bright modern colours in town)
  "me": {"skin": "#e0b08a", "hair": {"style": "messy", "color": "#4a2a18"},
         "outfit": {"torso": {"kind": "hoodie", "color": "#3ab89a", "strings": "#f2f2ee", "inner": "#2a2a34"},
                    "sleeves": {"color": "#3ab89a"}, "legs": L("#3a4a6a", "jeans", "#f2f2ee", "hightop", sole="#e84a8a")},
         "gear": {"backpack": "#e84a8a"}, "face": {"freckles": "#b8704a", "brows": "soft", "iris": "#4a6a3a"}},
  # Big Boots Bart: all black, dark red trim, silver band, two guns, a huge moustache and chunky boots
  "bart": {"skin": "#c8946a", "hair": {"style": "slickBack", "color": "#1a1210"},
           "outfit": {"torso": {"kind": "coat", "color": "#1e1c22", "trim": "#7a1a1e"}, "sleeves": {"color": "#1e1c22"},
                      "legs": L("#2a2830", "plain", "#3a2418", "boot")},
           "gear": {"cowboyHat": {"color": "#16141a", "band": "#b8b8c0", "brim": 1.25}, "holster": {"color": "#3a2418", "gun": "#e8e0c8", "both": True},
                    "beard": {"style": "moustache", "color": "#1a1210"}},
           "face": {"brows": "bushy", "iris": "#2a1a10", "nose": "curve"}},
  # the old sheriff: tan waistcoat, string tie, grey moustache, tin star
  "sheriff": {"skin": "#d8a07a", "hair": {"style": "bald", "color": "#c8c8c8"},
              "outfit": {"torso": {"kind": "waistcoat", "color": "#a87a48", "shirt": "#9ab8d8", "bow": "#2a2a2e", "chain": "#d8b048"}, "sleeves": {"color": "#9ab8d8"},
                         "legs": L("#3a3e4a", "plain", "#5a3a22", "boot")},
              "gear": {"cowboyHat": {"color": "#c8a878", "band": "#5a3a22"}, "holster": {"color": "#6a4a2a", "gun": "#3a2418"},
                       "beard": {"style": "moustache", "color": "#d8d8d8"}},
              "jewelry": {"star": "#e8c040"}, "face": {"brows": "bushy", "nose": "curve"}},
  # Bart's horse: black with a white blaze and socks, red blanket
  "horse": {"species": "horse", "coat": "#2a2428", "mane": "#121012", "muzzle": "#3a3438", "blaze": "#f2efe8", "socks": "#f2efe8",
            "bridle": "#7a1a1e", "saddle": {"color": "#5a3422", "blanket": "#7a1a1e"}},
  # the gang: three dusty outlaws in clearly different colours
  "gang1": {"skin": "#a8704a", "hair": {"style": "buzz", "color": "#3a2418"},
            "outfit": {"torso": {"kind": "plaid", "color": "#c89a2a", "color2": "#5a3a1a"}, "sleeves": {"color": "#c89a2a"}, "legs": L("#5a4a3a", "plain", "#3a2418", "boot")},
            "gear": {"cowboyHat": {"color": "#7a5a3a", "band": "#3a2418"}, "holster": {"color": "#3a2418"}, "scarf": "#c8202a",
                     "beard": {"style": "stubble", "color": "#2a1a10"}}, "face": {"brows": "thick"}},
  "gang2": {"skin": "#e0b08a", "hair": {"style": "long", "color": "#a86a3a"},
            "outfit": {"torso": {"kind": "denim", "color": "#4a6a8a", "collar": "#c8b890", "inner": "#e8e0d0"}, "sleeves": {"color": "#4a6a8a"}, "legs": L("#3a3a42", "plain", "#2a1a10", "boot")},
            "gear": {"cowboyHat": {"color": "#3a3a3e", "band": "#c8a040"}, "holster": {"color": "#2a1a10"},
                     "beard": {"style": "goatee", "color": "#a86a3a"}}, "face": {"brows": "soft"}},
  "gang3": {"skin": "#6a4430", "hair": {"style": "buzz", "color": "#1a1210"},
            "outfit": {"torso": {"kind": "coat", "color": "#4a5a32", "trim": "#2a3220"}, "sleeves": {"color": "#4a5a32"}, "legs": L("#4a3a2e", "plain", "#2a1a10", "boot")},
            "gear": {"cowboyHat": {"color": "#a8784a", "band": "#2a1a10", "brim": 1.1}, "holster": {"color": "#2a1a10"},
                     "beard": {"style": "stubble", "color": "#1a1210"}}, "face": {"brows": "bushy"}},
  # townsfolk at the windows and on the boardwalk
  "shopkeep": {"skin": "#e8c0a0", "hair": {"style": "bun", "color": "#6a3a22"},
               "outfit": {"torso": {"kind": "dress", "color": "#6a7ab8", "color2": "#f2efe8", "pattern": "gingham"}, "sleeves": {"color": "#6a7ab8"},
                          "legs": L("#6a7ab8", "skirt", "#3a2418", "boot")},
               "gear": {"apron": "#f2efe8"}, "face": {"lashes": True, "brows": "soft"}},
  "barber": {"skin": "#8a5a3a", "hair": {"style": "slickBack", "color": "#1a1210"},
             "outfit": {"torso": {"kind": "waistcoat", "color": "#5a3a7a", "shirt": "#f2e8c8", "bow": "#1a1a1a"}, "sleeves": {"color": "#f2efe8"},
                        "legs": L("#2a2a30", "plain", "#1a1a1a", "loafer")},
             "gear": {"beard": {"style": "moustache", "color": "#1a1210"}}, "face": {"brows": "thick"}},
  # background townsfolk (2026-12-05, zaiyh: "background characters that fit the setting")
  "preacher": {"skin": "#e0b08a", "hair": {"style": "sidePart", "color": "#8a8a8e"},
               "outfit": {"torso": {"kind": "coat", "color": "#22222a", "trim": "#f2efe8"}, "sleeves": {"color": "#22222a"}, "legs": L("#22222a", "plain", "#1a1a1a", "loafer")},
               "gear": {"bowler": "#1a1a20", "glasses": "#c8a040"}, "face": {"brows": "soft", "nose": "curve"}},
  "banker": {"skin": "#f0d2b4", "hair": {"style": "slickBack", "color": "#3a2418"},
             "outfit": {"torso": {"kind": "suit", "color": "#4a4a5a", "shirt": "#f2efe8", "tie": "#6a2a4a"}, "sleeves": {"color": "#4a4a5a"}, "legs": L("#4a4a5a", "check", "#1a1a1a", "loafer", stripe="#3a3a48")},
             "gear": {"bowler": "#5a4a3a", "beard": {"style": "moustache", "color": "#3a2418"}}, "jewelry": {"necklace": {"color": "#d8b048"}}, "face": {"brows": "thick"}},
  "prospector": {"skin": "#c88a5e", "hair": {"style": "messy", "color": "#d8d8d8"},
                 "outfit": {"torso": {"kind": "overalls", "color": "#c8a878", "denim": "#5a6a7a"}, "sleeves": {"color": "#c8a878", "length": 0.6}, "legs": L("#5a6a7a", "plain", "#4a3424", "boot")},
                 "gear": {"cowboyHat": {"color": "#8a6a4a", "brim": 0.95}, "beard": {"style": "full", "color": "#e0e0e0"}}, "face": {"brows": "bushy", "nose": "button"}},
  "townswoman": {"skin": "#d7a07c", "hair": {"style": "bun", "color": "#3a2418"},
                 "outfit": {"torso": {"kind": "dress", "color": "#b85a6a", "color2": "#f2e8d8", "pattern": "dots"}, "sleeves": {"color": "#b85a6a"}, "legs": L("#b85a6a", "skirt", "#3a2418", "boot")},
                 "gear": {"bonnet": {"color": "#f2e8d8", "ribbon": "#b85a6a"}}, "face": {"lashes": True, "brows": "soft"}},
  "farmkid": {"skin": "#e8c6a2", "hair": {"style": "messy", "color": "#d8a84a"},
              "outfit": {"torso": {"kind": "overalls", "color": "#e8dcc8", "denim": "#4a6a8a"}, "sleeves": {"color": "#e8dcc8"}, "legs": L("#4a6a8a", "plain", "#5a3a22", "boot")},
              "gear": {"cowboyHat": {"color": "#e0c890", "band": "#8a3a2a", "brim": 0.9}}, "face": {"freckles": "#c88a5a", "brows": "soft"}},
  "cowboy": {"skin": "#8a5a3a", "hair": {"style": "buzz", "color": "#1a1210"},
             "outfit": {"torso": {"kind": "denim", "color": "#7a5a3a", "collar": "#e8dcc8", "inner": "#6a8a9a"}, "sleeves": {"color": "#7a5a3a"}, "legs": L("#3a4a5a", "jeans", "#5a3a22", "boot")},
             "gear": {"cowboyHat": {"color": "#e8dcc0", "band": "#3a2418"}, "scarf": "#2a5a8a", "belt": "#3a2418"}, "face": {"brows": "thick"}},
}
import copy
cast["mestar"] = copy.deepcopy(cast["me"]); cast["mestar"].setdefault("jewelry", {})["star"] = "#e8c040"   # after the sheriff pins his star on the hoodie
cast["bartgrape"] = copy.deepcopy(cast["bart"]); cast["bartgrape"].setdefault("jewelry", {})["splat"] = "#6a1a8a"   # after the juice box bursts on him
for k, coat, mane in (("gang1h", "#8a5a32", "#3a2214"), ("gang2h", "#c8b8a0", "#6a5a4a"), ("gang3h", "#4a3a30", "#1a1410")):   # the outlaws' horses
    cast[k] = copy.deepcopy(cast["horse"]); cast[k].update({"coat": coat, "mane": mane, "muzzle": coat, "blaze": None, "socks": None})
    cast[k] = {a: b for a, b in cast[k].items() if b is not None}
json.dump(cast, open(os.path.join(HERE, "cast.json"), "w"), indent=1)
for name, keys in (("sheet_main", ["me", "bart", "sheriff", "horse"]), ("sheet_support", ["gang1", "gang2", "gang3", "shopkeep", "barber"]),
                   ("sheet_town", ["preacher", "banker", "prospector", "townswoman", "farmkid", "cowboy"])):
    json.dump({"program": "sheet.cast", "props": {"cast": {k: cast[k] for k in keys}}}, open(os.path.join(HERE, name + ".json"), "w"))
print(len(cast), "characters")
