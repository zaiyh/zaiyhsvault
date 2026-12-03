NEW = ["starstruck", "inLove", "dizzy", "wink", "cheeky", "grin", "crying", "sobbing", "holdingTears", "sleepy", "sweatSmile", "pout",
       "determined", "suspicious", "shocked", "surprised", "embarrassed", "gloomy", "fuming", "catSmile", "thinking", "squeeze", "proud", "awkward"]
FEATURES = [
    ("lashes + green eyes", {"lashes": True, "iris": "#3a8a4a", "brows": "soft"}, "#f0d2b4", ("halfUp", "#1a1414")),
    ("freckles + button nose", {"freckles": "#b8683a", "nose": "button", "brows": "soft"}, "#f0c8a0", ("pixie", "#e8742a")),
    ("thick brows + brown eyes", {"brows": "thick", "iris": "#6a3a1a"}, "#8a5a3a", ("flatTop", "#1a1210")),
    ("bushy brows, dot nose", {"brows": "bushy", "nose": "dot"}, "#e8c6a2", ("wolfCut", "#8a8e94")),
    ("lashes, mole, amber eyes", {"lashes": True, "mole": True, "iris": "#b8782a"}, "#c98f66", ("bigCurls", "#2a1810")),
    ("blue eyes, no blush", {"iris": "#3a6ac8", "blush": False, "brows": "soft"}, "#4a2c22", ("cornrows", "#120c0a")),
]
ANIM = [("tears", "crying", "tears"), ("stream", "sobbing", "stream"), ("sweat", "sweatSmile", "sweat"), ("blush", "pout", "blush"),
        ("vein", "fuming", "vein"), ("gloom", "gloomy", "gloom"), ("sparkles", "starstruck", "sparkles"), ("hearts", "inLove", None),
        ("spiral", "dizzy", None), ("eyeRoll", "blank", "eyeRoll"), ("glance", "suspicious", "glance"), ("lookAround", "surprised", "lookAround"),
        ("shiver", "nervous", "shiver"), ("wink", "grin", "wink"), ("chatter", "worried", "chatter"), ("sleepy", "blank", "sleepy")]
