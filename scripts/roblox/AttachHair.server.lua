--[[
AttachHair (Script): puts a hair Accessory on a character the way Roblox itself does,
with Humanoid:AddAccessory, which snaps the Handle's attachment to the head's matching attachment.
No manual Welds, no CFrame offsets.

Set up in Studio:
  ServerStorage > Hairs   (a Folder holding the hair Accessories)
  Workspace > Dummy       (an R6 or R15 rig with a Humanoid)
Change HAIR_NAME and TARGET below, then press Run.
]]

local ServerStorage = game:GetService("ServerStorage")

local HAIR_NAME = "MyHair"                    -- Accessory name inside ServerStorage.Hairs
local TARGET = workspace:WaitForChild("Dummy") -- the character model to dress

-- Where a hair attachment sits on a head with none: the centre of the top of the head
-- (R6 head: 0, 0.6, 0 -- the same spot Roblox's own rigs use).
local function headTop(head: BasePart): Vector3
	return Vector3.new(0, head.Size.Y / 2, 0)
end

-- 2 + 3: the Accessory must hold a Part named Handle (not anchored, not colliding)
-- that contains a HairAttachment or HatAttachment.
local function prepareAccessory(acc: Accessory): Accessory?
	local handle = acc:FindFirstChild("Handle")
	if not (handle and handle:IsA("BasePart")) then
		warn(("AttachHair: %s has no Part named Handle; skipped"):format(acc.Name))
		return nil
	end
	handle.Anchored = false
	handle.CanCollide = false
	handle.Massless = true

	local att = handle:FindFirstChild("HairAttachment") or handle:FindFirstChild("HatAttachment")
	if not (att and att:IsA("Attachment")) then
		-- A loose mesh with no attachment: create one at the point that should touch the top of the head.
		-- Measured on a hair worn in Studio: that point is 0.13 studs under the hair's top,
		-- 0.055 studs in front of its middle (the hair's front facing the Handle's -Z).
		att = Instance.new("Attachment")
		att.Name = "HairAttachment"
		att.Position = Vector3.new(0, handle.Size.Y / 2 - 0.13, -0.055)
		att.Parent = handle
		warn(("AttachHair: %s had no attachment; added an estimated HairAttachment"):format(acc.Name))
	end
	return acc
end

-- 5: the head must have an attachment with the same name, or AddAccessory has nothing to snap to.
local function ensureHeadAttachment(character: Model, name: string): boolean
	local head = character:FindFirstChild("Head")
	if not (head and head:IsA("BasePart")) then
		warn("AttachHair: the character has no Head")
		return false
	end
	if not head:FindFirstChild(name) then
		local a = Instance.new("Attachment")
		a.Name = name
		a.Position = headTop(head)
		a.Parent = head
		warn(("AttachHair: Head had no %s; created one at the top of the head"):format(name))
	end
	return true
end

local function attachHair(character: Model, template: Accessory): Accessory?
	local humanoid = character:FindFirstChildOfClass("Humanoid")
	if not humanoid then
		warn("AttachHair: the character has no Humanoid")
		return nil
	end
	local acc = prepareAccessory(template:Clone())
	if not acc then return nil end
	local att = acc.Handle:FindFirstChild("HairAttachment") or acc.Handle:FindFirstChild("HatAttachment")
	if not ensureHeadAttachment(character, att.Name) then
		acc:Destroy()
		return nil
	end
	humanoid:AddAccessory(acc) -- 4: Roblox welds the Handle so the two attachments meet
	return acc
end

local template = ServerStorage:WaitForChild("Hairs"):FindFirstChild(HAIR_NAME)
if template and template:IsA("Accessory") then
	attachHair(TARGET, template)
else
	warn(("AttachHair: no Accessory named %s in ServerStorage.Hairs"):format(HAIR_NAME))
end
