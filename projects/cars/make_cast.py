"""Cast for video 5 (cars). usage: python3 projects/cars/make_cast.py -> projects/cars/cast.json (+ the 12 classmates from bikes)"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
bikes = json.load(open(os.path.join(HERE, "..", "bikes", "cast.json")))
L = lambda color, style="plain", shoes="#2a2a2e", shoeStyle="sneaker", **kw: {"color": color, "style": style, "shoes": shoes, "shoeStyle": shoeStyle, **kw}
cast = {
  # narrator "Shoebox": new racing jacket and the new mullet
  "me": {"skin": "#c88a5e", "hair": {"style": "mullet", "color": "#3a2214"},
         "outfit": {"torso": {"kind": "racerJacket", "color": "#2a8a7a", "color2": "#f2efe4", "stripe": "#f2b43a", "badge": "#e8582a"},
                    "sleeves": {"color": "#2a8a7a"}, "legs": L("#3a4a6a", "jeans", "#f2efe8", "hightop", sole="#f2b43a")},
         "gear": {"watch": "#f2b43a"}, "face": {"freckles": "#8a5a3a", "brows": "soft", "iris": "#5a3a22"}},
  # Dex: the bus-long racer; purple jersey, quiff, shades-style glasses
  "dex": {"skin": "#f2d0b0", "hair": {"style": "quiff", "color": "#d8a84a"},
          "outfit": {"torso": {"kind": "jersey", "color": "#6a3ac8", "color2": "#f2f2ee", "number": 1},
                     "sleeves": {"color": "#6a3ac8"}, "legs": L("#2a2a34", "track", "#f2f2ee", "hightop", stripe="#f2f2ee", sole="#6a3ac8")},
          "gear": {"headband": "#f2f2ee", "watch": "#d8d8dc"}, "face": {"brows": "thick", "iris": "#3a6a9a"}},
  # Dex's little sister (fever): new high ponytail, flowery dress
  "sis": {"skin": "#f2d0b0", "hair": {"style": "highPony", "color": "#d8a84a"},
          "outfit": {"torso": {"kind": "dress", "color": "#f2a8c0", "color2": "#f2f2ee", "pattern": "flowers"},
                     "sleeves": {"color": "#f2a8c0"}, "legs": L("#f2a8c0", "plain", "#f2f2ee", "flat", socks="#f2f2ee")},
          "face": {"lashes": True, "freckles": "#d8906a", "brows": "soft"}},
  "grandma": {"skin": "#c88a5e", "hair": {"style": "crownBraid", "color": "#e0e0e4"},
              "outfit": {"torso": {"kind": "cardigan", "color": "#a83a5a", "inner": "#f2e8d0", "buttons": "#f2e8d0", "patches": "#7a2a42"},
                         "sleeves": {"color": "#a83a5a"}, "legs": L("#4a4a5a", "pleated", "#3a2418", "loafer", stripe="#3a3a48")},
              "gear": {"glasses": "#c8a040"}, "face": {"lashes": True, "brows": "soft", "nose": "button"}, "jewelry": {"earrings": "#e0c060"}},
  "dad": {"skin": "#c88a5e", "hair": {"style": "flatTop", "color": "#2a1a10"},
          "outfit": {"torso": {"kind": "puffer", "color": "#e8742a"}, "sleeves": {"color": "#e8742a"},
                     "legs": L("#5a5a4a", "cargo", "#4a3424", "boot")},
          "gear": {"beard": {"style": "stubble", "color": "#2a1a10"}, "backpack": "#2a5a8a"}, "face": {"brows": "thick"}},
  "doctor": {"skin": "#8a5a3a", "hair": {"style": "sleekLong", "color": "#1a1210"},
             "outfit": {"torso": {"kind": "labCoat", "color": "#f4f4f0", "inner": "#5ab8c8"}, "sleeves": {"color": "#f4f4f0"},
                        "legs": L("#5ab8c8", "plain", "#f2f2ee", "clog")},
             "gear": {"stethoscope": "#2a3a6a", "watch": "#d8d8dc"}, "face": {"lashes": True, "brows": "soft", "iris": "#3a2214"}, "jewelry": {"earrings": "#e0c060"}},
  "busdriver": {"skin": "#a8704a", "hair": {"style": "cap", "color": "#2a5a3a"},
                "outfit": {"torso": {"kind": "waistcoat", "color": "#2a5a3a", "shirt": "#e8e4d8", "bow": "#c8a040"}, "sleeves": {"color": "#e8e4d8"},
                           "legs": L("#2a3a2a", "plain", "#1a1a1a", "boot")},
                "gear": {"beard": {"style": "full", "color": "#3a2418"}, "belt": "#3a2418"}, "face": {"brows": "bushy", "nose": "curve"}},
  "mayor": {"skin": "#e0b08a", "hair": {"style": "slickBack", "color": "#b8b8bc"},
            "outfit": {"torso": {"kind": "suit", "color": "#2a2a3a", "shirt": "#f2f2ee", "tie": "#c8202a"}, "sleeves": {"color": "#2a2a3a"}, "legs": L("#2a2a3a", "plain", "#1a1a1a", "loafer")},
            "gear": {"sash": {"color": "#c8202a", "rosette": "#e8c04a"}, "beard": {"style": "moustache", "color": "#b8b8bc"}}, "face": {"brows": "bushy", "nose": "curve"}},
}
for k, v in bikes.items():
    if k.startswith("k"): cast[k] = v
json.dump(cast, open(os.path.join(HERE, "cast.json"), "w"), indent=1)
print(len(cast), "characters")
