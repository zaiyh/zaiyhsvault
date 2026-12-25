-- Wickham: the stone bridge where the street crosses the stream. Run: run_wick.py props+bridge
local D = reset("Bridge")
local function lp(b, lx, lz) local x, z = toPlan((b.cf * CF(lx, 0, lz)).Position); return { x, z } end
local red, yel, pink, white, blue = C(196, 70, 80), C(230, 190, 90), C(214, 120, 160), C(236, 232, 222), C(120, 110, 190)
-- ===== the bridge (stream at z about -26 where the lane crosses) =====
do
  local br = G("Bridge", D)
  local y0 = gy(0, -6)
  local function bw(x, z, y) return W(x, z, y0 + y) end
  P(br, "Deck", V(16, 1.4, 32), CF(bw(0, -26, -0.6)), C(112, 108, 104), M.Cobblestone)
  for _, e in { -1, 1 } do
    P(br, "Parapet", V(1.4, 3.4, 34), CF(bw(e * 8.4, -26, 1.4)), C(132, 126, 116), M.Cobblestone)
    P(br, "ParapetCap", V(1.8, 0.4, 34.4), CF(bw(e * 8.4, -26, 3.3)), stoneDark, M.Slate)
    P(br, "Face", V(0.9, 6, 32), CF(bw(e * 7.7, -26, -4.2)), C(120, 114, 106), M.Cobblestone)
    for _, zz in { -43.6, -8.4 } do P(br, "Pier", V(2.6, 5, 2.6), CF(bw(e * 8.4, zz, 2.0)), C(120, 114, 106), M.Cobblestone); P(br, "PierCap", V(3, 0.5, 3), CF(bw(e * 8.4, zz, 4.7)), stoneDark, M.Slate) end
  end
  for _, zz in { -38, -14 } do P(br, "Abutment", V(16, 9, 4), CF(bw(0, zz, -5.6)), C(104, 100, 96), M.Cobblestone) end
  P(br, "ArchDark", V(14, 5, 20), CF(bw(0, -26, -4)), C(26, 26, 30), M.Slate)
  local pq = P(br, "DatePlaque", V(0.2, 1.2, 3), CF(bw(7.6, -26, 2.2)), C(150, 148, 140), M.Slate)
  label(gui(pq, Enum.NormalId.Left, 60), "WICKHAM BRIDGE", 0.5, 0.5, 0.9, 0.6, C(40, 40, 44), F)
end
return "bridge: " .. #D:GetDescendants() .. " instances"
