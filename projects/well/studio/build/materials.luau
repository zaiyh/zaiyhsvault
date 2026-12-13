-- The Well (copied from name-bell): the library's textured materials on the built sets (Sky Drill look; zaiyh 2026-12-12: "the textures").
-- Run after square.luau and home.luau. Variants live in MaterialService (LIB_* packs, already in the place).
-- Only the big plain surfaces change: brick, timber, planks, paving. Flat-coloured props keep the Old Souls look.
local MAP = {
	[Enum.Material.Brick] = { "LIB_StoneWall" },
	[Enum.Material.Wood] = { "LIB_Timber" },
	[Enum.Material.WoodPlanks] = { "LIB_OakPlanks" },
	[Enum.Material.Cobblestone] = { "Flagstone MV", Enum.Material.Pavement },
}
local n = 0
for _, root in { workspace:FindFirstChild("WL_Village"), workspace:FindFirstChild("WL_Home") } do
	if root then
		for _, p in root:GetDescendants() do
			local m = p:IsA("BasePart") and MAP[p.Material]
			if m then
				if m[2] then p.Material = m[2] end
				-- the packs come in 4 tilings of the same texture; mixing them hides the repeat across neighbouring parts
				local k = (math.floor(p.Position.X / 7) + math.floor(p.Position.Z / 7)) % 4
				p.MaterialVariant = m[1]:sub(1, 4) == "LIB_" and (k == 0 and m[1] or m[1] .. k) or m[1]
				n += 1
			end
		end
	end
end
return n
