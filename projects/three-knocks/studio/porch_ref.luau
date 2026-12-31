-- PORCH: outside to +z, the house behind the door at -z (the same house, turned round). Upstairs window over the door: floor y 11.05, glassless opening y 13 to 18.4.
T = BACK frontdoor() upstairs() inside() light("PointLight", "UpLight", V(0, 18.6, 3.2), 1.3, 14, PEACH) light("SpotLight", "UpFace", V(0, 12, -7), .5, 18, PEACH, false, V(0, 15.5, 1), 60)
T = CF() shell() outside() light("SpotLight", "MoonL", V(-14, 24, 26), .7, 50, C(140, 168, 236), true, V(0, 4, 0), 80) NIGHT.haze = 0 grade(NIGHT)
