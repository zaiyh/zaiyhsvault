import re, sys
root="projects/well/studio/"
nb=open("projects/name-bell/studio/Shots.lua",encoding="utf-8").read().split("\n")
src=open(root+"Shots.src.lua",encoding="utf-8").read()
blk=lambda a,b:"\n".join(nb[a-1:b])
src=src.replace("--@H1@",blk(16,173)).replace("--@H2@",blk(237,249)).replace("--@H3@",blk(289,324)).replace("--@H4@",blk(467,547)).replace("--@H5@",blk(215,236))
# PICK: keep what solve_angles.py wrote into the last Shots.lua (Name Bell's picks never carry over)
import os
pick="local PICK = {}   -- filled by scripts/roblox/solve_angles.py"
if os.path.exists(root+"Shots.lua"):
    m=re.search(r"^local PICK = \{.*$",open(root+"Shots.lua",encoding="utf-8").read(),flags=re.M)
    if m and "A12" in m.group(0) or (m and m.group(0).startswith("local PICK = {}")): pick=m.group(0)
src=re.sub(r"^local PICK = \{.*$",lambda _:pick,src,count=1,flags=re.M)
src=re.sub(r"^local TIGHT = \{.*$","local TIGHT = { G18 = true, H9 = true, J10 = true }",src,count=1,flags=re.M)
# shot sizes (zaiyh 2026-12-13: Old Souls mix, not Name Bell's wall of mediums). Old Souls, 150 shots counted:
# wide/establishing ~25%, full figure ~30%, waist-up medium ~20%, inserts ~15%, close-ups ~10%.
# measured: blocky heads read as close-ups below ~6 body-studs of frame; full x3.8 (~9), MED x2.3 (~6)
# close() frames FULL figure by default (lens low, looking slightly up); MED for dialogue; TIGHT for the peaks.
SIZES = 'local MED = { B2 = true, B12 = true, D1 = true, D3 = true, C6 = true, F17 = true, G3 = true, G13 = true, G15 = true, G19 = true, G20 = true, H2 = true, H8 = true, J8 = true, J15 = true }   -- B5 B9 G8 J14 out: QA read them as giant Gran faces'
src=re.sub(r"^local TIGHT = \{.*$","local TIGHT = { F15 = true, G18 = true, G23 = true, H9 = true, J10 = true, J13 = true, D5 = true }\n"+SIZES,src,count=1,flags=re.M)
oldc = "  if not TIGHT[CUR] then d0, d1 = d0 * 1.7, d1 * 1.7; aim = (aim or 1.5) - 0.7; dh = math.max(dh or 0, 0.1) end"
assert oldc in src
src=src.replace(oldc, """  if MED[CUR] then d0, d1 = d0 * 2.3, d1 * 2.3; aim = (aim or 1.5) - 0.7; dh = math.max(dh or 0, 0.1)
  elseif not TIGHT[CUR] then d0, d1 = d0 * 3.8, d1 * 3.8; aim = (aim or 1.5) - 1.6; dh = -0.5 end   -- full figure: whole body in the set, lens at chest height""")
# TALK with speakers, in the order of the quoted lines in script.txt
who=["Gran","Gran","Gran","Ned","Tom","Gran","Gran","Gran","Gran","Gran","Me","Gran","Gran","Gran","Gran","Ned","Tom","Me","Gran"]
talk=open(sys.argv[1],encoding="utf-16").read() if open(sys.argv[1],"rb").read(2)==b"\xff\xfe" else open(sys.argv[1],encoding="utf-8").read()
rows=re.findall(r'\{ (\d+), "([012]+)" \}',talk)
assert len(rows)==len(who),(len(rows),len(who))
src=src.replace("--@TALK@","local TALK = {\n"+"\n".join(f'  {{ {a}, "{b}", "{w}" }},' for (a,b),w in zip(rows,who))+"\n}")
drv="\n".join(nb[1138:1229])
drv=drv.replace('local LEADS = { Me = true, Mum = true, Mayor = true, Tam = true, Pell = true }','local LEADS = { Me = true, Gran = true, Tom = true, Ned = true, Baker = true }')
drv=drv.replace('for _, who in { "Me", "Mum", "Mayor", "Pell" } do','for _, who in { "Me", "Gran", "Ned", "Tom" } do')
drv=re.sub(r"  -- rope lines are thin.*?\n  end\n(?=  if SETS)", "", drv, flags=re.S)
assert "ROPES" not in drv
# extras between the lens and the subject: clear out to 85% of the focus distance (A2/A6/D2: a villager's back filled the frame)
assert "along < fz * 0.6" in drv
drv=drv.replace("along < fz * 0.6","along < fz * 0.85")
# whites clipped in Studio (Gran's hair, white arms) in the room: that set is exposed under and carries lift= (below)
_e="(o.exposure or 0) + 0.3   -- v2: Old Souls is ~1.35x brighter"
assert drv.count(_e)==1
drv=drv.replace(_e,"(o.exposure or 0) + 0.3   -- v2: Old Souls is ~1.35x brighter; a set with lift= is exposed under and lifted in studio_rec")
# the set tells studio_rec its midtone lift: only dark interiors (room) are exposed under, so day sets keep their blacks
_r='return string.format("%d %s %.2f", i, s.name, t)'
assert drv.count(_r)==1
# studio_vrec asks once which frames carry a lift (lift=X only reaches studio_rec through frame()'s return): "f0:f1:lift;..."
_f="function M.frame(i)"
assert drv.count(_f)==1
drv=drv.replace(_f,'''function M.lifts()
  local o = {}
  for k, s in S do local l = SETS[s.set].lift
    if l then local t1 = (S[k + 1] and S[k + 1].t0) or M.END; o[#o + 1] = string.format("%d:%d:%s", math.floor(s.t0 * FPS + 0.5), math.floor(t1 * FPS + 0.5), l) end end
  return table.concat(o, ";")
end
'''+_f)
drv=drv.replace(_r,'return string.format("%d %s %.2f", i, s.name, t) .. (SETS[s.set].lift and (" lift=" .. SETS[s.set].lift) or "")')
# a speaker on a closed-mouth frame was marked talking without a face set: the shot's emotion never showed (G19 grinned)
_t='if on and used[r] then if lv > 0 then mouth(r, lv) else talkers[r] = true; r:SetAttribute("QA_Talk", true) end end'
assert drv.count(_t)==1
drv=drv.replace(_t,'if on and used[r] then mouth(r, lv) end')
# solver: a lens inside a stone or 1.6 studs from a wall is never clean (A11/B1/C4 hid behind the well rim)
dotl="  if dot < 0.3 then bad += 20 + (0.3 - dot) * 20 end\n"
assert src.count(dotl)==1
src=src.replace(dotl, dotl+"""  for _, q in workspace:GetPartBoundsInRadius(p, 0.3) do if q.Transparency < 0.6 and not q:IsDescendantOf(workspace.Actors) then bad += 12 break end end
  do local rq = RaycastParams.new(); rq.FilterType = Enum.RaycastFilterType.Exclude; rq.FilterDescendantsInstances = { workspace.Actors }
    local hq = workspace:Raycast(p, (tg - p).Unit * 1.6, rq); if hq and hq.Instance.Transparency < 0.6 then bad += 12 end end
""")
# wall guard on every shot and set (v2 sheet: 24 lenses sat inside walls, stalls and the well roof)
i0=drv.index("  if o.clipfix and SETS[s.set].clip ~= false then"); i1=drv.index("  if SETS[s.set].fill then P.Fill.CFrame")
drv=drv[:i0]+"""  if o.clipfix ~= false then
    local fz = focus or 10
    rp.FilterDescendantsInstances = { A, P }
    local inside = false
    for _, p in workspace:GetPartBoundsInRadius(cf.Position, 0.2) do
      if p.Transparency < 0.6 and not p:IsDescendantOf(A) and not p:IsDescendantOf(P) then inside = true break end
    end
    -- only a blocker AT the lens (it fills the frame); the well rim or a stall further off is foreground, Old Souls style
    local fwd = workspace:Raycast(cf.Position, cf.LookVector * math.min(1.6, fz * 0.4), rp)
    if inside or (fwd and fwd.Instance.Transparency < 0.6) then
      -- step the lens toward the subject until it is out of the solid and the view ahead is open (at most 4 studs)
      local function solidAt(c)
        for _, p in workspace:GetPartBoundsInRadius(c.Position, 0.2) do
          if p.Transparency < 0.6 and not p:IsDescendantOf(A) and not p:IsDescendantOf(P) then return true end
        end
        local h2 = workspace:Raycast(c.Position, c.LookVector * math.min(1.6, fz * 0.4), rp)
        return h2 ~= nil and h2.Instance.Transparency < 0.6
      end
      for k = 1, math.min(16, math.floor(fz * 0.35 / 0.25)) do   -- never past 35% of the way to the subject: further made giant close-ups
        local c2 = cf + cf.LookVector * 0.25 * k
        if not solidAt(c2) then cf = c2 break end
      end
    end
  end
"""+drv[i1:]
src=src+"\n---------------------------------------------------------------- frame driver\n"+drv.split("\n",1)[1]+"\n"
open(root+"Shots.lua","w",encoding="utf-8").write(src)
print("lines",src.count("\n"),"shots",len(re.findall(r'^shot\(',src,flags=re.M)))
