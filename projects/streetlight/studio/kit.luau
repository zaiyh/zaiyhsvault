-- Streetlight hero props from the catalog (stage 3: story objects are real meshes, never part-built):
-- the boy's tin lunchbox and the lamplighter's wooden ladder. Result: ServerStorage.SL_Kit, and a close-up stand
-- beside the cast lineup (Workspace.SL_Props.KitStand) for the approval still.
local IS, SS, C = game:GetService("InsertService"), game.ServerStorage, Color3.fromRGB
local kit = SS:FindFirstChild("SL_Kit"); if kit then kit:Destroy() end
kit = Instance.new("Folder"); kit.Name = "SL_Kit"
local rep = {}
local function grab(name, id, fix)
  local ok, m = pcall(function() return IS:LoadAsset(id) end)
  if not ok then rep[#rep + 1] = name .. " failed: " .. tostring(m); return end
  local acc = m:GetChildren()[1]; local h = acc and acc:FindFirstChild("Handle")
  if not h then rep[#rep + 1] = name .. " has no Handle"; return end
  h = h:Clone(); h.Name = name; h.Anchored = true; h.CanCollide = false
  for _, d in h:GetChildren() do if d:IsA("JointInstance") or d:IsA("WeldConstraint") or d:IsA("LuaSourceContainer") or d:IsA("Attachment") then d:Destroy() end end
  if fix then fix(h) end
  h.Parent = kit; rep[#rep + 1] = ("%s %s %.1f x %.1f x %.1f"):format(name, h.ClassName, h.Size.X, h.Size.Y, h.Size.Z)
  return h
end
grab("Lunchbox", 9179904256, function(h) h.Size = h.Size * 1.5 end)
-- the catalog ladder is a 3-rung stub (2.6 tall). The lamplighter's ladder is four of them scaled 1.5 and stacked, rails
-- meeting end to end: 15.6 tall, enough to reach a lamp head.
local seg = grab("LadderSeg", 12609973001, function(h) h.Size = h.Size * 1.5 end)
if seg then
  local lad = Instance.new("Model"); lad.Name = "Ladder"
  for k = 0, 3 do local c = seg:Clone(); c.Name = "Seg" .. k; c.CFrame = CFrame.new(0, seg.Size.Y * (k + 0.5), 0); c.Parent = lad; if k == 0 then lad.PrimaryPart = c end end
  seg:Destroy(); lad.Parent = kit
end
kit.Parent = SS
local props = workspace:FindFirstChild("SL_Props") or Instance.new("Folder", workspace); props.Name = "SL_Props"
local old = props:FindFirstChild("KitStand"); if old then old:Destroy() end
local st = Instance.new("Model"); st.Name = "KitStand"; st.Parent = props
local i = 0
for _, h in kit:GetChildren() do local c = h:Clone(); c.Parent = st
  if c:IsA("Model") then c:PivotTo(CFrame.new(53000 + 30 + i * 8, c.PrimaryPart.Size.Y / 2 + 0.05, -3) * CFrame.Angles(0, math.rad(200), 0)) else c.CFrame = CFrame.new(53000 + 30 + i * 8, c.Size.Y / 2 + 0.05, -3) * CFrame.Angles(0, math.rad(200), 0) end
  i += 1 end
return table.concat(rep, "; ")
