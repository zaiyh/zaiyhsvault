-- HOME: inside to +z, the street outside the door at -z. Door plane z 0.
T = CF() frontdoor() house() inside() T = BACK outside()
light("SpotLight", "NightIn", V(0, 7, 14), 1.2, 26, C(120, 150, 230), false, V(0, 2, -4), 60)
grade({ clock = 0, amb = C(84, 66, 64), out = C(60, 70, 104), exp = .3, tint = C(255, 240, 228), con = .16, haze = .2 })
