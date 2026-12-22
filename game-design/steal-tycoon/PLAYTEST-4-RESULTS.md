# Playtest 4 results (zaiyh's video 2026-12-21 14:35, 5 min, with voice)

Source: `C:\Users\isaia\Videos\2026-12-21 14-35-50.mp4`, transcribed on this PC (faster-whisper). The times are in
the video. A Toxic Storm event was running for most of it (fast test schedule).

| # | Time | What zaiyh said / showed | Status |
|---|---|---|---|
| 1 | 0:01-0:07 | "The way it looks, it's not good at all; I can't really tell the models." The whole view is washed in a pale yellow haze. | REAL CAUSE (found 2026-12-21 evening): the HUD's full-screen Flash layer was on from spawn, not the sky or fog. Fixed in MakeHud. The golden-hour sky was reverted for the wrong reason. |
| 2 | 0:33-0:45, 5:00 | Clicking the Weapon hotbar item opens the weapon upgrade screen; it shouldn't. Later: remove this weapon from the game, "we're gonna make weapons". | To do: remove the weapon + Weapon item. |
| 3 | 0:54-1:00 | "Why is this right here? I told you to place them using a real engine, not code." (decor placed by script, e.g. planters outside the lab front) | To do: remove the script-placed props zaiyh doesn't want. |
| 4 | 1:22, 3:08-3:14 | Can't use the Lucky Wheel; the spin isn't near the wheel. "Everything that has an interact should be right in front of it." | To do: every button in front of its model. |
| 5 | 1:27-1:56 | Wanted them pushed all the way back, never done. Likes the ones without the podiums behind. | Unclear which: check frames. |
| 6 | 2:12-2:18 | "Stupid stuff over here." The lab stays that size, back here. Likes those windows: make the whole building windows like that. | Needs a check: which windows. |
| 7 | 2:30-3:03 | BIGGEST ISSUE: these models look bad and sit in the worst spot. Put the wave gate right here; the thing that puts out the luck (star) monsters goes right here, feeding the conveyor belt. | To do: move the star gate / wave gate where he pointed. |
| 8 | 3:18 | Can't open the shop. | To do |
| 9 | 3:28 | The Rebirth Shop goes inside everybody's lab. | To do |
| 10 | 3:34 | Doesn't like how this looks (again). | Check the frame |
| 11 | 3:46 | Waves: "we'll figure that out later". | Later |
| 12 | 3:59 | Push the stores all the way back; get rid of the extra store. | To do |
| 13 | 4:04-4:16 | "You made the lab the way I wanted, you just never deleted the old lab." Delete the old lab, move its assets over, and make sure it sits on the ground. | To do: find the old pill-window shell seen in game (not in the editor's mesh list). |
| 14 | 4:20-4:48 | The wheel right in front of a lab is "kind of stupid". Put it by the conveyor belt, extend the conveyor, and give it better detail. | To do |
| 15 | 4:56 | Remove the old Fortnite HUD at the bottom right. | To do |

## Found 2026-12-21 (after zaiyh's explanation)
- The glass lab swap was never written to disk (my script changed the editor copy without marking it modified). The
  session loaded the OLD labs, and during events the glass look shells appeared on top: two labs overlapping.
- Fixed: the 8 lab files now use SM_LabPodGlass (checked on disk: 8 glass, 0 old). All 1270 actors were re-saved, so
  earlier moves (labs to the wall, hub shops, rebirth shop) should now be in the session too. Validation: 3121/0.
- Checked: the event/bought looks only recolour the glass lab's trim (refs/lab_event_looks_2026-12-21.jpg), so with the
  glass lab saved there is no second building during events.
- Also now saved: the old Rebirth kiosk and old sign boards parked under the map (probably the "extra store" in the video).
- Plan sent for his yes (refs/layout_plan_2026-12-21.jpg): luck machine beside the main machine facing down the belt with
  its lane curving into the belt; whole wheel into the gap between lab 1 and lab 2 by the Lab Store (like STB's Luck Shop +
  wheel); Rebirth Shop inside every lab.

## Built 2026-12-21 after his "Yes, build it" (saved and checked on disk; not tested in game)
- Luck machine: real star portal back on (it was a placeholder in game), beside the main machine facing down the belt,
  lane curves into the belt. Gate file on disk: SM_StarGate + MI_StarGate, no SM_Aura.
  **Fell back to the placeholder again, fixed at the root 2026-12-21 8:11 PM:** PB_StarGate (copy of PB_Jar) had SM_Aura as its
  own class mesh, so each rebuild undid the placed copy. uefn/fix_star_gate_default.py sets SM_StarGate on the class;
  held after a Verse rebuild. Any new prop copied from PB_Jar needs its class static_mesh set the same way.
- Wheel: stand + disc + spin button + sign together at x 2900, between lab 0 and lab 1 (gap 2362..3437), facing the belt.
- Rebirth Shop (he picked A, back-left): one stall per lab (0.8 scale, under the upper floor), button in front at 1 m,
  "REBIRTH SHOP" sign; hub kiosk parked under the map; ShopKioskButtons = the 8 lab buttons (uefn/rebirth_shop_in_labs.py).
  24 actors on disk, Verse device saved, validation 3121/0. Picture: refs/rebirth_shop_in_lab_2026-12-21.jpg.

## Built 2026-12-21 evening ("Do the next fixes first"; saved, on disk, validation 3121/0; not tested in game)
- Row 2, weapon: Granters list emptied (nobody gets the bat; the 4 granters stay in the level), WEAPON slot out of the item
  bar (SHOP, SPEED, PASSES, HOME), NEW WEAPON card hidden on the Rebirth screen. Until the slap glove (built later the same day) nobody could
  knock out a thief (traps still work). Check in game: does Fire still use a bar item with empty hands, also on mobile?
- Row 15, Fortnite's own item box bottom right: HUD controller ShowPlayerInventory + ShowEquippedItemInfo = NO.
- Rows 4 + 8 ("can't open the shop", "can't use the wheel"): the Lab Store, Luck and wheel buttons were Fortnite's default
  plate, edge-on to the player, radius 0. Now hidden with a 1.5 m radius like the buttons that worked. The 8 trap and 5
  keypad buttons keep their plate (no model of their own) and turn to face the player. Script: uefn/button_reach.py.
  All 115 buttons are within 37 cm of a model.
- Row 3 (0:55) = a planter on the lab floor between the pads: old layout on disk.
- Row 14 (4:44) = the plain dark block at the FAR END of the belt: extend the belt to that wall, replace the block.
- Row 14 BUILT: the belt runs to the far wall (ML2_BeltSeg13, BeltLength 14072) into SM_BeltEnd, a small sibling of the main
  machine (glowing mouth, strip curtain, slime tanks, beacons). STB reference: 5:33 in his video, the carpet runs into a dark
  framed doorway in the wall. Old block MLM_BeltEndCap parked under the map. blender/belt_end_mesh.py, uefn/belt_to_wall.py,
  picture refs/belt_end_2026-12-21.jpg. Validation 3122/0, on disk. Monsters move about 7 % faster (still 30 s end to end).
- Row 12 (3:59) re-listened: "push these all the way back" = the labs, which zaiyh says already touch the wall. Nothing left.
- Row 1 fog (not the cause of the haze, see row 1): the earlier cut missed Secondary Fog Density (0.03 on all 6 ML2_EventSky*); set to 0. Look plan 2-6 built, see LOOK-PLAN.md.
