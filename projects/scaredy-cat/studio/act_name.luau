-- s47, the insert: the tag lies in the lamp light, filling the frame
sculpt("cape_tag", CF(-2.3, 6, 2) * A(0, _G.TAGY or 0, 0), .5) light("SpotLight", "TagL", -4.2, 8.6, .6, 1.5, 14, C(255, 206, 140), true, 60, V(-2.3, 6, 2))
local t = SS.Outfits.Brother["Right Arm"]:Clone() t:ClearAllChildren() t.Size = V(.42, 1.3, .42) t.Anchored = true t.CFrame = CF(O + V(-1.0, 6.2, 2.9)) * A(rad(90), rad(24), 0) t.Parent = K
