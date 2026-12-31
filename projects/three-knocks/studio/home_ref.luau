-- HOME: inside to +z, the street outside the door at -z. Door plane z 0.
T = CF() frontdoor() upstairs() inside() T = BACK shell() outside()
light("SpotLight", "NightIn", V(0, 7, 14), 1.2, 26, C(120, 150, 230), false, V(0, 2, -4), 60)
grade({ clock = 0, amb = C(84, 66, 62), out = C(50, 58, 90), exp = .3, tint = C(255, 240, 226), con = .18, haze = 0 })
