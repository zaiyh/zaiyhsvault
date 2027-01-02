# Engine facts: Roblox Studio

How Studio behaves and its traps, oldest to newest. Search it (`grep -n -i "<word>" workflow/engine.md`), do not read it through. Its opinions on look,
mood and camera are history: the skills win. Recorder settings: `recording.md`.

How to make video in Roblox Studio without it breaking. Look and pacing come from Old Souls (`lab/old-souls-study.md`), never from here.
Distilled 2026-12-11 from github.com/laSenu/roblox-in-this-town (MIT); only the technical parts were kept, plus our own finds.

## Rendering: frame by frame, never live
- A shot is a pure function of time: `frame(t)` poses every character, face, prop, light and returns the camera. No state carried between frames,
  so any frame renders alone and a render resumes.
- A script loop does the frames (never one tool call per frame). Name frames by global index; skip ones that exist; retry a failed capture up to 5x.
- Before: `settings().Rendering.EditQualityLevel = Enum.QualityLevel.Level21` ("Automatic" lowers detail). Render one warm-up frame (a swapped
  face texture shows one capture late). After (in `finally`): camera back to `Fixed`, quality back to `Automatic` (a Scriptable camera is
  saved with the place and kills mouse look).
- ~0.3-0.9 s per frame. Studio must stay visible: a covered window gives empty frames and, after a while, every MCP call times out.
- Crop 9:16 from the measured viewport height (changes after a restart), scale to 1080x1920.
- Script client: `%LOCALAPPDATA%\Roblox\Versions\<newest>\StudioMCP.exe`, JSON-RPC one object per line (`initialize`, `notifications/initialized`,
  `tools/call` execute_luau / screen_capture with camera_position + look_at_position). Pick the Studio by place name; only one process owns it.
- `video_capture` (live) is only for quick looks: it drops frames and drifts.

## Animation
- Deterministic playback per frame: `track:Play(0)` once, `AdjustSpeed(0)`, set `TimePosition`, then `Animator:StepAnimations(0)`.
  Stop every track not used this frame (old tracks blend in).
- Our animations: Mixamo converted to R6 KeyframeSequences (`assets/mixamo/`, asset 129879089716357), played via
  `KeyframeSequenceProvider:RegisterKeyframeSequence`. Walk ~3.6 studs/s, run ~7.
- **Cast rigs saved as stills are fully Anchored: unanchor all but HumanoidRootPart, or animations do nothing.** Reset posed shoulder C0s.
- Code poses go on `Motor6D.C0` (fixed table of R6 rest C0s, never read back from the model), not `.Transform` (the animator overwrites it).
  Needs `StarterPlayer.AvatarJointUpgrade = Disabled` (set by hand).
- No arm poses on top of a walk; start a walk ~0.2 s after a pose. A walk must end before a turn starts (else a one-frame body jump).
- Place characters by the feet (hip ~3 studs up), ground height from a downward raycast at each spot.
- Hand props: after posing, `prop:PivotTo(rightArm.CFrame * CFrame.new(0, -1.05, 0) * CFrame.Angles(math.rad(-90), 0, 0))`.
- Lying down: rotate the whole model about the feet over ~0.35 s with ease-out.
- Reactions start 6-8 frames after the event; head first, body 3-6 frames later. Extras: random phase, smaller motion, never in sync.

## Faces
- Newest (2026-12-28): a face on one flat card slides off a round head from a low or side lens. Drawn faces go on three plates on the head's curve: `R.faces` in
  `library/scene-match/example/room.luau`. The card below is for picture faces seen from the front.
- Sharp faces: an image on a card in front of the head, not a decal (decals render blocky):
```lua
local card = Instance.new("Part"); card.Size = Vector3.new(1.25, 1.25, 0.05); card.Transparency = 1; card.CanCollide = false; card.Massless = true
local w = Instance.new("Weld"); w.Part0 = head; w.Part1 = card; w.C0 = CFrame.new(0, 0, -0.62); w.Parent = card  -- Weld, NOT WeldConstraint (draws a green square)
card.Parent = head
local g = Instance.new("SurfaceGui"); g.Face = Enum.NormalId.Front; g.SizingMode = Enum.SurfaceGuiSizingMode.PixelsPerStud; g.PixelsPerStud = 400; g.Parent = card
local im = Instance.new("ImageLabel"); im.BackgroundTransparency = 1; im.Size = UDim2.fromScale(1, 1); im.Parent = g
```
- Preload face textures. Shouts, screams, effort sounds: one strong face, not the talking mouth (talking faces are friendly).
- Count accessories after dressing: R6 silently drops layered clothing and many new hairs. Hair or moustache over the eyes/mouth: pick another.

## Light
- Before every render, switch off every post effect we do not own, and always DepthOfField/Blur in Studio (they blur near characters and kill
  anti-aliasing; the Old Souls soft background is added in post). Keep exactly one Atmosphere and one ColorCorrection.
```lua
local OURS = { MyCC = true, MyBloom = true }
for _, root in ipairs({ game.Lighting, workspace.CurrentCamera }) do
  for _, e in ipairs(root:GetDescendants()) do
    if e:IsA("PostEffect") and (not OURS[e.Name] or e:IsA("DepthOfFieldEffect") or e:IsA("BlurEffect")) then e.Enabled = false end
  end
end
```
- Night / dark rooms: a fill `PointLight` (Shadows false, Range ~16, Brightness ~1, slightly cool) on an invisible part placed each frame a few
  studs in front of the camera towards the subject. Faces stay readable.
- Night room in a day place: dark window panes, `Reflectance` ~0.04 on dark objects (else they mirror the blue sky).
- Story lights `Shadows = false` unless the shadow matters (render speed). Too many lamps blow out a room.
- One colour world per place; neon mixed with pastels reads shrill.

- Many practical lights tint the whole set (Shield Summon throne hall 2026-12-15): 22 orange torch PointLights
  (0.9) + chandeliers (1.1, range 26) turned cream stone orange and lit the window smoke orange. Find it with a still
  with every set light off; then keep practicals low (0.4-0.8) and near-white for big-range ones (chandeliers).
  look_deep warmth R-B 2.69x -> 1.65x Old Souls.

## Camera (maths only; framing and pacing = Old Souls)
- Blend look directions as yaw/pitch, never as vectors (opposites cancel and the view tips into sky/floor):
```lua
local function angles(d) return math.atan2(-d.X, -d.Z), math.asin(math.clamp(d.Y / d.Magnitude, -1, 1)) end
local y1, p1 = angles(look1 - pos1); local y2, p2 = angles(look2 - pos2)
local dy = ((y2 - y1 + math.pi) % (2 * math.pi)) - math.pi
local yaw, pitch = y1 + dy * u, p1 + (p2 - p1) * u
local dir = Vector3.new(-math.sin(yaw) * math.cos(pitch), math.sin(pitch), -math.cos(yaw) * math.cos(pitch))
```
- Frame height H at distance D: D = H / (2 tan(FOV/2)). 9:16 frame width = 0.5625 x height.
- Raycast head-to-camera line of sight (walls, props, cars, signs; not tree crowns or lamp posts). Blocked: try 35/70/110 degrees around, then
  the other side. Never < ~2.5 studs from a head, < ~1.2 from a prop, < ~2 studs high. Invisible blockers in window openings.
- Same subject, two very different angles: blend the look-at point, or cut. After a character turns, use a fixed camera position.
- Looking along +Z, +X is screen-left (rows come out mirrored).
- Look targets within ~35 degrees of the body; stage speakers ~45 degrees to camera; groups open towards camera (horseshoe), never backs to lens.

## Sets and kits
- Creator Store search: `apis.roblox.com/toolbox-service/v2/assets:search?searchCategoryType=Model&query=...` (votes, script count, triangles);
  thumbnails `thumbnails.roblox.com/v1/assets?...`; make a sheet and pick by eye. Only what reaches the Old Souls bar; building is the default.
- Strip every `LuaSourceContainer`, `ClickDetector`, `ProximityPrompt`, `Sound`, `Remote*`, `Bindable*`, `Tool` (one cafe had 50 scripts). Anchor all.
  Keep kits in ServerStorage; clone pieces into the scene.
- Places are builder code (rebuildable), solid walls in a `Buildings` folder (camera collision), named anchors for story spots.
- Interiors as film sets: one open side, floor apron in front, real materials.
- Every place has its people doing the place's activity (queue, eat, carry, work), staged in depth. Walker lanes must not cross story marks.
- Archive (don't delete) trees, stands, lamp posts near the camera path for a shot. Props sit on the side away from the camera.
- Terrain snaps to 4-stud cells and pokes through roads: carve under roads or use parts.

## Effects
- Never partial transparency on body parts or hair (sorting flicker; hair loses its front layer at ~0.1).
- Vanish: 3-4 one-frame white Highlight blinks with a tiny jump, 0.2 s full white, then neon cubes that fly out and shrink (size, not transparency).
- BillboardGui does not show in `screen_capture`: use camera-facing parts with a SurfaceGui, or 2D overlays in post.
- `TextScaled` stops at 100 px: lower `PixelsPerStud` until the longest word fits. Signs: `LightInfluence = 0`, check the front face in a still.
- Particles frozen per frame: `TimeScale = 0`, emit manually.
- Particles vanish behind ANY part between them and the camera, even window glass at Transparency 1: leave windows
  open (no glass part). Studio also stops drawing particles ~250 studs from the camera: scale a far backdrop with
  fire or smoke toward the set (Model:ScaleTo about the camera point scales the emitters too). Particles also only
  spawn and move near the REAL editor camera; screen_capture's camera is a one-frame move, so far fire looked empty or
  frozen. For a still: set workspace.CurrentCamera to the shot, wait one smoke lifetime (~12 s), then capture.
  (Shield Summon, 2026-12-15)

## Studio and MCP traps
- A `--` comment before `end` on the same line breaks a whole chunk ("Failed to parse").
- `_G` state dies with Studio: keep one "load everything" command; save the place regularly. "Device removed" = driver reset: let the user press OK.
- Catalog HTTP 429: wait, search less at once.

- Checks and the actor folder (2026-12-15, Shield Summon): overlap_check and tech_check scanned a hard-coded `workspace.Actors`, so a
  shot module keeping its cast elsewhere got a hollow PASS on another video's stale actors. A shot module sets `M.ACTORS`, `M.PROPS`,
  `M.total`. A PASS where every shot says "no face in view" = the check isn't looking at your actors. After a Studio restart update
  only `studio_rec.STUDIO` (overlap_check and run_luau read it).
- Faint painted mouths (maids): `talk_faces.py ... grin 120` (6th arg = darkness cut-off). A mouth under ~15 px draws dots: draw it by hand.

- After a Studio restart, face images (uploaded talk/emotion faces) draw blank on the first render of a shot, as plain
  skin-coloured heads that look like the backs of heads. Render a few warm-up frames (any --frames list) before judging
  stills or starting a recording. (Shield Summon V1, 2026-12-15.)
- Switching to the DSR resolution (2880x1620) while Studio is open: Studio may survive, but don't call
  open_application("Roblox Studio") to bring it forward: that starts a second copy and the first one closed. Close or
  minimise the NVIDIA Control Panel instead (the recorder grabs whatever window is on top: a covered Studio records flat
  blue frames).

## Found 2026-12-11
- Studio was on EditQualityLevel Automatic: materials rendered flat and untextured in every still. Set Level21 before ANY still or capture, not only renders. This alone was most of the gap to Old Souls detail.
- The viewport was 1736x586 (panels eat the height): FOV 70 vertical is ~128 deg across, so stills look warped and a 9:16 crop is only ~330 px wide. Give the viewport a tall window (close bottom panels) before judging or rendering.
- Creator Store search hits are mostly keyword-stuffed spam uploads; rank by toolbox API votes + verified + scriptCount 0 + meshPart count, then look.
- Never start Roblox Studio from the Start menu while it is open: that entry runs RobloxStudioInstaller, which closes the open Studio (it happened 2026-12-11; cloud autosave kept the work). Reach the open window through the taskbar instead. The studio_id changes after a restart: call list_roblox_studios again.
- Opening Studio when it is NOT running (2026-12-19): run the exe itself, never the Start menu/installer:
  `%LOCALAPPDATA%\Roblox\Versions\version-*\RobloxStudioBeta.exe -task EditPlace -placeId 115403878921302 -universeId 10783049335`
  (opens 3newwwww straight away, MCP connects in ~40 s; new studio_id -> set REC_STUDIO for run_luau/run_set).
- **Studio keeps a PNG of every capture on C:** `%LOCALAPPDATA%\Roblox\tmp-capture-storage` (`wob-*`, about 2 MB each, never cleaned). By 2026-12-27
  it held 30 GB, C: hit 0 bytes and captures failed with "Empty JPEG image (DNL not supported)" (Memory Shop, frame 516). Check free space on C: before a long
  recording, and record in chunks of about 100 frames that delete only their own copies after the frames are saved on D: (zaiyh approved clearing the old ones).
- Blank grey screen_capture = Studio window minimized (it renders nothing). Restore it BEHIND zaiyh's windows without
  focus: user32 ShowWindow(h, 4) then SetWindowPos(h, HWND_BOTTOM=1, flags 0x13). Also check CurrentCamera.FieldOfView
  before judging a capture: a past video left it at 20.5 (looked like the camera was 5 studs from everything).
- Viewport set up 2026-12-11: Avatar Settings and Terrain Editor closed, ribbon collapsed (double-click a ribbon tab) -> 1452x823.
- **Roblox Studio videos are 30 fps** like Old Souls (zaiyh, 2026-12-11; briefly 60, changed back the same day): frame(t) at t = i/30, ffmpeg -r 30.

- Catalog clothes on our R6 rigs: the Friend rig has no standard attachments (HairAttachment, HatAttachment, FaceFrontAttachment, NeckAttachment, BodyBackAttachment...), so Humanoid:AddAccessory welds nothing. Add them first, then weld each Handle to the matching body attachment. Prefer face-accessory shades (FaceFrontAttachment) over hat-type ones, which can sit inside the head. Catalog search: catalog.roblox.com/v1/search/items/details?Keyword=...&Category=3 (classic clothes) or 11 (accessories); InsertService:LoadAsset works for free-to-insert catalog items even when insert_asset 404s.

- generate_scene (2026-12-11 test, underground village): builds a layout (houses, lanterns, beams, stalls, props) in a few minutes, but raw it is far below Old Souls: no cave walls or ceiling (sky shows), bare black floor, sparse props, orange flat lighting, lanterns give no light. Its models land in a Folder named after the scene, not in GeneratedLayout (that stays empty). Treat it as a blockout only: enclose the set, dress the floor and every surface in shot, then relight. Always send zaiyh a side-by-side with Old Souls frames, never just a verdict.

- Dressed-corner test (2026-12-11): terrain box (Rock fill, Air carve, Ground floor + Cobblestone lane) closes any AI set in one call. generate_mesh props (async, about 1-2 min each, 5 in parallel) come in at random scale: rescale to a target footprint with ScaleTo and ground them by bounding box. Keep a character in every shot. Remaining gap to Old Souls: everything is too orange and saturated (pull wood saturation down to about 0.6, use whiter, cleaner key light), AI props can look glossy, add small clutter at eye level. Usage: one wide check plus one final shot per set; no other screenshots.
- Colour fix that worked (2026-12-11): Ambient 92,86,80; ColorCorrection tint 255,249,242, saturation -0.08; bloom 0.45 at threshold 1.9; atmosphere density 0.22 neutral; lantern lights 255,220,180 at 1.1; a high warm-white key light (255,242,226, shadows) plus a cool soft fill; set colours with saturation over 0.45 cut to 0.65x; terrain greys (ground 112,100,88, rock 112,106,100). The scene reads clean instead of orange. Still to add: warmth on the lit side only.
- Textures (2026-12-11): generate_material variants render BLANK in this place: their MetalnessMap uploads sit in moderation ('Asset is not approved for the requester'), and clearing the map did not bring them back. Use approved store packs instead. Roblox's own 'Realistic Material Variants - Duvall Drive' (10841357434, 950 up) works: Wood Floor Rough MV on house parts (Material Wood), Mud MV and Flagstone MV as terrain base overrides (fill the floor with Mud/Pavement via FillBlock; ReplaceMaterial raised the floor). Gravel MV stayed flat. It has no planks or rock; next candidate for those is the [ST] PBR MEGA Pack 11143672263 (864 up, 96%).
- Store models: InsertService:LoadAsset refuses most store models ('not authorized'); the insert_asset MCP tool inserts them fine. Store wheelbarrows were all unrated, and 8823211368 has a one-sided tray (renders as a frame). zaiyh called the AI wheelbarrow terrible: AI props are fine as background clutter, never as a hero prop near the camera.
- Floor check (2026-12-11): a terrain floor filled to y -4..0 read y=2 by raycast, burying every prop by 2 studs (workbench legs, logs, wheelbarrow). Always raycast the floor before placing props and ground them on the hit, not on y=0. Hero props near the lens: build blocky from parts with the set's own material (zaiyh preferred this over AI and store models).
- Blender props (2026-12-11, zaiyh: "make them in Blender and then put them in Studio"): build with code in headless Blender
  (bevel modifier with harden normals, procedural wood/metal baked to one 1024 atlas, AO baked in, one joined mesh),
  export .glb, then Studio File > Import (tick Anchored). It uploads and lands at the right size in studs. Template:
  scripts/blender/props/wheelbarrow.py (about 1 min). Don't launch Studio with computer-use open_application: it runs the
  installer, which restarts Studio and closes the place (Team Create kept everything). Raycast floors from y=10, not 60:
  the cave ceiling is above.

## Cave mood lighting (zaiyh 2026-12-11: "the lighting is too bright")
The flat look came from a high grey Ambient (92,86,80) lighting everything evenly, plus one big white work light (b 1.6, range 34).
Cave preset that works: Ambient (50,40,34), OutdoorAmbient (30,25,22), Exposure -0.15, EnvironmentDiffuseScale 0.2,
EnvironmentSpecularScale 0.15, ColorCorrection contrast at least 0.12. Lanterns: PointLight b 1.5, range 16, colour (255,165,85),
so each lights a small warm pool. The work light: b 0.5, range 20, warm. Keep Ambient high enough that shadows hold detail; never pure black.
**Approved by zaiyh (2026-12-11: 'more warm, yellow lights for sure, looks great'):** lanterns yellow (255,205,95), b 1.7; work light (255,210,120); Ambient (60,44,26); OutdoorAmbient (36,27,16); ColorCorrection tint (255,236,200). Use this as the default warm-interior mood.
**Then "too dark" (zaiyh, 2026-12-11), so the current default warm interior is:** Ambient (118,96,66), OutdoorAmbient (70,56,38),
Exposure +0.1, ColorCorrection tint (255,242,220), lanterns (255,212,125) b 2.2 range 20, work light b 0.9 range 24.
A stronger yellow tint made rock lemon-coloured, so warm the lights, not the tint. Light dark corners with a nearby lantern, not more ambient.

## Blender .glb into Studio: facing and pivots (2026-12-11)
- A model built in Blender facing -Y arrives in Studio facing -Z. The kit templates store a pivot turned 180 degrees, so after PivotTo(cf) the model faces +Z of cf.
  Backwards panels are invisible from the front (back faces are culled). Check a new set from its open side, not only where terrain sits behind it.
- Import lands each model at the camera; set WorldPivot from GetBoundingBox (bottom centre) in Luau.
- Several .glb files at once: put them in one folder, type "a.glb" "b.glb" in the File > Import name box, then press Start Import in the Import Queue.
- Terrain: FillBall fills the whole sphere, including air above the ground, so dig craters with an Air ball placed above the surface.
  Raycasts against terrain filled in the same script may miss: fill in one call and measure in the next.
- Sets away from other terrain need rock terrain around them (FillBlock rock, then hollow it with Air), or the sky shows through the gaps.
- Lighting is global: one ModuleScript (ServerStorage.SetMoods) holds a mood per set; apply it before recording.

## Found 2026-12-11 (Sky Drill prep)
- **Terrain snaps to 4-stud voxels.** A thin FillBlock or an Air cut smaller than 4 studs barely changes the surface. Use blocks at least 4 wide, on the 4-grid.
  - Paving over existing ground can raise it by up to 2. After any terrain pass, re-seat characters and props by raycast.
- **Walls instead of terrain cliffs:** clean edges come from Part walls (retaining walls, ramp side walls, pit rings), with the terrain beyond them flattened. Never leave a raw terrain slope in a city.
- **R6 seated legs:** Mixamo sitting_idle leaves R6 legs hanging. Pose the hips on C0:
  - Right Hip: `CFrame.new(s,-s,0) * fromMatrix(0, (0,0,-1),(0,1,0),(1,0,0)) * Angles(0,0,+90°)`
  - Left Hip: `CFrame.new(-s,-s,0) * fromMatrix(0, (0,0,1),(0,1,0),(-1,0,0)) * Angles(0,0,-90°)`
  - s = Torso.Size.Y/2, so it works at any ScaleTo.
- **Animations in Edit mode:** Animator:StepAnimations(0) poses rigs. Suit pieces held on by WeldConstraint (unanchored, massless) follow the limbs.
- Studio gets minimized while zaiyh uses the PC, and captures then come back empty. Restore it from the taskbar, never with open_application.

## Script capture of a whole video (Sky Drill, 2026-12-11)
- `scripts/roblox/studio_rec.py <Shots.lua> <out>` drives StudioMCP.exe over stdio (`studio_mcp.py`): pushes the shot module,
  then per frame `require(Shots).frame(i)` + screen_capture, about 0.65 s a frame. `rec_mids.ps1` makes a one-frame-per-shot
  review sheet: always review a sheet (and Old Souls framing) before the full record.
- 9:16 from a landscape viewport: roll the camera 90 deg, set FOV from the frame's horizontal FOV, rotate the capture +90 (not -90).
- Edit mode does not move Part1 when a joint changes: place every part from the HRP through its joints yourself (`solve` in
  Shots.lua). Re-read the joints every frame (SetRigs.clip swaps them), and use only joints whose two parts are in that rig.
- Cloned avatars keep accessory welds to the rig they came from (here City.People): one solve then drags the other rig's
  parts across the map. Re-point every weld whose part is outside its own rig; weld legacy hats (no attachments) to Head with
  C0 = (0, 0.5*scale, 0), C1 = AttachmentPoint.
- An anchored root still creeps a little each frame in Edit: pin the King's HRP every frame or he ends up lying on the throne.
- Camera-in-geometry fix: ray from the aim point back to the lens; if it hits something the lens-to-aim ray does not, the lens is
  inside it: move in front. Skip it where props sit between lens and subject on purpose (throne arms), and park extras whose
  root is in the near 60% of the lens path.
- Place a camera from the subject's own facing (`sub`/`subPush`: yaw, distance, height), not world offsets: world offsets broke
  every time a rig faced the other way.
- `ensureProps` only builds when ShotProps is missing: delete the folder after changing a prop's build code.
- PowerShell `Set-Content -Encoding utf8` writes a BOM, which Luau rejects: read module files with utf-8-sig.

## Sky Drill v2 fixes (2026-12-12, after zaiyh's v1 notes: gliding, no mouths, fake drill spin, head-top glitches, soft picture)
- **Animator track limit:** tracks from older module copies keep playing (about 60 at weight 1) and new ones never start, so
  legs freeze and characters glide. Stop every track from `Animator:GetPlayingAnimationTracks()` before playing a clip, and
  give rigs fresh Animators after a module re-push.
- **Anchor every rig part, not only the root.** In Edit, writing an unanchored part's CFrame drags its whole assembly, root
  included: Riko's unanchored necklace swung him backwards or tilted him 39 deg in v1. `solve()` places every part itself.
- **Crisp 1080x1920 without upscaling:** `studio_rec.py --tiles` pitches the frame's own camera to 3-4 angles about its centre
  (pure rotation, so tiles stitch exactly) at a tile focal of 1.05x the output's, then remaps each output pixel's ray into its
  tile (cv2.remap Lanczos). About 2 s a frame. The old rolled capture upscaled 645 px to 1080 (1.67x) and was soft.
- **DepthOfField and Blur stay off in Studio** (Shots.frame turns them off every frame).
- **Talking mouths:** a MouthCard welded to the head front (C0 = (0,0,-0.62*headY)), SurfaceGui at 400 px/stud, a skin-tinted
  soft patch (ImageColor3 = Head.Color) over the drawn mouth, then a mid or wide open mouth (assets/roblox/mouths, uploaded).
  Per-frame levels from the narration's loudness over each quoted span: `scripts/roblox/mouth_levels.py`. Only quoted lines
  move; shouts and laughs hold the wide mouth. Patch about 1.75x the mouth width, or the drawn smile's outline shows as a ring.
- **Spins:** above about 0.5 rad a frame a spin aliases to standing still. A catalog pendant is one mesh with its cord, so a
  spinning drill is a prop (DrillBit) placed on the chest after solve. A model whose PrimaryPart is a turned cylinder pivots on
  that cylinder's axes: leave PrimaryPart empty and use WorldPivot.
- **Accessories:** re-seat every accessory the way AddAccessory does (weld Part0 = the rig part holding the same-named
  Attachment, C0 = that attachment, C1 = the handle's): 11 villager hairs were 0.1-0.4 studs off (sunk over eyes).
  Check a lineup of the whole cast before recording; post-apocalyptic villagers get no modern caps (Digger3: miner's hard hat).
- Camera traps found on the v2 review sheet: an orbit radius that passes through another actor, a camera that turns 180 deg
  to "look at the sky" behind itself, a camera below the surface the actors stand on, grass tufts at lens height.
- **Graphics next to Old Souls** (zaiyh, 2026-12-12: "grainy, graphics weak"): Old Souls' upload is only 360x640, so its clean
  look is lighting and softness, not resolution. Ours was flat ambient light (moods put Ambient near 0.46) with environment
  light at 0.2. Shots.useSet now halves Ambient, sets EnvironmentDiffuse/Specular to 1, soft shadows, bloom threshold 1.15,
  +contrast/+saturation. Capture supersamples 1.25x (stitch larger, INTER_AREA down): smooths edges and texture stair-steps.
  More supersampling needs a wider viewport (Studio's side panels leave 1452 px; 1.6x would need 12 tiles a frame).
- Ending reveal: hide the watcher (pivot +5000 after R.ending) until the beat that reveals it; Lua `c and nil or x` is always x.
- **Talking mouths, v3 (replaces the MouthCard above; zaiyh 2026-12-12: "making a circle around the mouth").** Never lay a
  card over a face: a skin patch always shows a ring. Swap the face itself, like Old Souls: `scripts/roblox/talk_faces.py`
  takes the face (thumbnails.roblox.com gives 700x700 PNGs of any decal/image asset), erases the drawn mouth in the image
  (decal: alpha 0, so the real head shows; painted head texture: inpaint), draws mid/wide open mouths in the face's own ink,
  and Shots `faceLevel` swaps Decal.Texture (or the head accessory's SpecialMesh.TextureId for faces painted on a mesh).
  Uploaded set: assets/roblox/talkfaces. upload_image needs a local http.server that really serves the folder (check 200 first).
- **Look pass (Old Souls grade), 2026-12-12.** Studio refuses script writes to Lighting.Technology, and DOF/Blur break
  near characters, so the look is finished in `studio_rec.polish()` on every frame (REC_POLISH=0 for raw):
  bilateral smoothing (texture grain out, edges kept), a glow from luminance hot spots only (a blue sky must not glow),
  a light soften, an S-curve, a highlight roll-off, +14% colour, a warm shift and a vignette. Fix burnt faces at the source
  (per-set `exp`: the village is -1.15), not in the grade. Dark close-ups get `{ exposure = 0.6 }` on the shot.
- Every quoted line gets the talking-face swap (Sky Drill: Big Bro, King; laughing villagers and the Chief too).
- **Lighting pass findings (2026-12-12).** Lighting is already LightingStyle Realistic + PrioritizeLightingQuality (the
  Unified Lighting name for Future; Technology itself is script-locked). The bad casts came from the LIGHTS, not the grade:
  three 215,240,110 lights at brightness 4 turned the quake/shaft rock sickly green (now 255,225,185), and 232 deep-orange
  lanterns made skin lemon-yellow (each moved 35% toward white, attribute Desat). The grade then only part-neutralises the
  frame's cast (30% grey-world), with no warm shift. Throne room exp 0.85. Check a one-frame-per-shot sheet before recording.
- Legacy accessories (no attachment, `AttachmentPoint` + HeadWeld) can sit low on scaled heads: raise HeadWeld.C0
  (Chief's WizardBeard +0.32).

- Floating hair (Sky Drill v2): the Chief's catalog WizardBeard is a beard+hair-band mesh that hovered off his bald head; nudging its HeadWeld only moved the gap. Fixed by swapping to a face-attachment beard (catalog 103970674901498) seated on FaceFrontAttachment and scaled by head size. Check hair from the side in a lineup, not just by attachment offsets: a seated accessory can still float if the mesh itself is shaped for another head.

- Grade vs Old Souls (zaiyh side-by-side, Sky Drill v2): our look pass had drowned everything orange and blown faces white. Old Souls keeps colour near neutral with soft light. Now: bloom 0.3 at threshold 1.6, ColorCorrection tint 70% toward white and no saturation boost, polish glow 0.12, S-curve 0.18, grey-world 60%, saturation +4%. Always judge the grade in a strip next to Old Souls frames, never on its own.

- Old-style hairs with no Attachment (Digger4/Kid4 spiky hair, mesh 76056263) seat at the head top with AttachmentPoint identity and ride high, leaving a gap in close-ups. Drop the weld C0 by 0.27 x head height. The attachment-seat check skips these, so include legacy hats in the side-profile lineup.

- Sky Drill v2 review fixes: (1) Background villagers' legacy hairs were swapped for an attachable catalog hair (14603284727, spiky black, seats on FaceCenterAttachment), scaled by head size. (2) Surface Concrete terrain colour was 206,204,198, which read as white void under the cast (zaiyh: 'what are they standing on?'), so it is now 128,126,120. (3) An escort march must never share the heroes' line: the soldiers walk right behind them, not through them or between them and the camera.

- Emotions (zaiyh 2026-12-12: 'they're getting captured, why are they making smiley faces?'): every face carries its beat. scripts/roblox/emotion_faces.py redraws a round-eyed line face as angry (glaring lids, brows down at the inner end, scowl) or scared (worried brows, wide eyes, mouth open), each with rest/mid/wide mouths for talking. In Shots.lua the EMO table maps shot code -> {rig = emotion}, and faceLevel swaps to EMOFACE for it. Default grins only on happy beats.
- Camera: never put the lens below the floor or near the feet tilted up at the sky; characters read as hanging in the air. G2b is now over the shoulder.

- Dread face (zaiyh: a higher-dimensional being scrambles the mind): emotion_faces.py 'dread' gives pinprick pupils pointing different ways, mismatched brows (one shot up, one knotted), a chattering zig-zag mouth and a sweat drop. A reaction needs a shot that SHOWS the faces. Upturned faces are framed from along their gaze (above and in front, the watcher's point of view), with arms posed below the faces.

- Recording above the monitor's size (tested 2026-12-12): set a custom device in StudioDeviceSimulatorService (phone form, 1920x1080, Portrait, ScalingMode ActualResolution), then toggle Studio's built-in Video Record (open_plugin VideoRecord/Toggle). It saves 1072x1920 30 fps H.264 (~10 Mbps) to %USERPROFILE%\Videos\Roblox, from Studio's own render, not the screen. The MCP screen_capture of the same viewport comes back only 607x1080. Hide the View Selector cube first: it is recorded. The recording is real time, so frame-stepped shots need syncing when pulled out.

- studio_vrec.py, the fast 1080x1920 recorder (built 2026-12-12): portrait device on Actual Resolution plus Studio's Video Record. Frames go in batches of 60, each opened and closed by a white neon card in front of the lens. Pose times (os.clock) are stretched to fit between the two flashes, because the recording's clock drifts about 1%, and each frame is taken from the middle of its 0.2 s hold. It waits 1.5 s after every cut because lighting takes about 1 s to settle after a camera jump; the old --tiles frames at cuts have visible lighting seams for the same reason. Sync proven exact on the spinning drill (46 of 46 frames). It runs at about 0.37 s a frame versus about 3 s for --tiles. Metal parts reflect darker in Video Record (the gold drill read green), so use SmoothPlastic for props that must keep their colour.

- Video Record stops by itself at 14 min (840 s): studio_vrec.py now makes one recording per 2100 frames. Its open_plugin Toggle is a real toggle whatever 'open' says, so never press it twice. A flash next to a white sky pose merges into one long white run, and pair() handles that case. --resync <vrec_sync.json> re-extracts from a saved recording without Studio.

- studio_vrec.py speed (2026-12-12): a 0.1 s hold is exact (174 of 174 frames, including fast motion), and posing runs at about 0.23 s a frame. Frame extraction now runs on 6 threads, about 2x faster (it had been 0.36 s a frame on one thread). A full 93 s video takes about 15 min to record plus about 7 min to extract. Next speed-up: extract one recording while the next is being recorded.

- **require() is cached per ModuleScript for the whole Studio session** (Sky Drill, 2026-12-12). Changing a module's Source does not reload it for code that requires the original instance. Always require a fresh :Clone() of any module you edit (Shots.lua does this for SetRigs). A check that clones while the real code does not will pass on code that never runs.


## QA system (built 2026-12-12, name-bell; MASTER-PROMPT "NO-HICCUP SYSTEM")
- `studio_vrec.py` now does it on every recording: (b) pushes QA.lua and every .lua beside Shots.lua, reads each module's
  Source hash back from Studio and refuses to record on a mismatch, or if Shots.lua requires a pushed module without
  `:Clone()`; (c) waits for ContentProvider's queue to empty before each frame; (a) samples every on-screen rig per frame
  (feet gap by raycast, only for feet the camera can see; accessory seat error; face texture; leg swing; position) into
  `<out>/qa.jsonl`, then runs `qa_check.py`, which writes `qa_report.txt` and `qa_sheet.jpg` (failures in red).
- Shots.lua hints, set on a rig inside frame(): `QA_Walk` (walking: must travel and swing legs), `QA_Talk` (speaking: face
  must change over the line), `QA_Air` (off the ground on purpose), `QA_Spin` on a prop (must turn 0.03-0.5 rad a frame).
- (e) framing sheet: `studio_vrec.py Shots.lua <out> --mids 0.6` records one frame per shot through the same checks.
- Then I read the sheet and the report against `workflow/send.md`. No reviewer agent unless zaiyh asks.
- First test (Sky Drill 880-920): the feet check flagged kids hidden behind Big Bro until it learned to skip unseen feet.

## Lighting and atmosphere (2026-12-13)
From a Roblox lighting tutorial zaiyh sent (reference videos/lighting-atmosphere-tutorial.mp4 + .txt). Old Souls stays
the bar; these are the Studio moves that serve it.
- Pick ONE mood per set first. The same set reads sunny or eerie from lighting alone.
- ClockTime places the sun and the shadows: aim for light-to-dark across the subject, not flat light.
- Day: Lighting.Brightness higher, LightingStyle Realistic + PrioritizeLightingQuality (our place already has both;
  Technology is renamed and unreadable from scripts), Ambient with a yellow undertone.
- Atmosphere density, haze and glare tinted to complement the set's main colours. Skybox that matches the build.
  Bloom only for sun and lamp glow. SunRays mild. Depth of field mostly off.
- ColorCorrection: small tweaks only. A little warmth by day; at night reset the warmth and tint slightly blue.
- Night: night ClockTime, a very dark Ambient, low Brightness, no glare. Clouds with higher Cover and Density for a heavy sky.
- **Two PointLights per lamp the eye should catch:** a bright short-range one and a dim long-range one (about 0.3x
  brightness, 3x range). The room fills and corners stop going dead black, while the lamp keeps its pool. Built into
  library/sets/living_room as `lamp()`.
- No ambient sound loops (room tone, rain, forest, birds): zaiyh, 2027-01-01. Only sounds of things the story shows.
- Studio quality: Edit Quality Level was Automatic (drops shadows when busy); studio_rec now pins Level 21 per recording.

## Found 2026-12-19 (Eyes Down look gate)
- screen_capture's Edit view runs at automatic quality: Marble floors showed blue "pool water" and far SurfaceGui signs
  showed blank, while studio_rec (EditQualityLevel 21) recorded grey marble and readable signs. Judge looks on recorder
  frames only.
- Portrait frames (camera rolled 90) are only ~23 deg wide at a 40 deg story fov: a face-to-face two-shot needs ~18 studs
  of distance, else both people fall off the edges. Over-the-shoulder: lens 2 studs behind and 1 to the side of the
  near shoulder, aimed at the far face.
- Future-lighting sun shadows are soft: a 0.3-stud window bar throws a blurry band, not a crisp line. A shadow clue needs
  bare surface under it (props on a desk hid it) and ambient low enough (96 read, 136 washed it out).
- A face TextureID set right before a capture can render blank in the first frame: PreloadAsync the ids first.
- A Mixamo clip with root turns (nervously_look_around) can face a rig away from its lookAt: check stills of who faces whom.
- studio_rec skips frames already on disk; re-record with --force.

## Found 2026-12-22 (One More Second build)
- **A ViewportFrame draws nothing in a SurfaceGui that is parented under a workspace part** (not even its background colour). Host the SurfaceGui in `StarterGui` with `Adornee` = the part: then it draws in Edit and in stills. Used for the hall photos (`projects/one-more-second/studio/photos.luau`): live picture-in-picture, no image upload.
- **A `Glass`-material sheet in front of a SurfaceGui hides it.** Picture glass = SmoothPlastic, Transparency 0.9, a little Reflectance.
- **Catalog accessories often report `AccessoryType` Unknown.** Tell hair from the rest by name ("hair" in the Accessory's Name), not by type.
- **Recolouring catalog hair:** clear the handle's `TextureID` (and any SurfaceAppearance), then set `Color`.
- **Blazer shirt sheets can stop above the waist** (bare skin band under the jacket). A white torso BodyColor reads as the shirt tucked in.
- **`rec_gate.py` blocks any shell command that contains the recorder script's file name**, even a search of that file. Don't mention it in commands that are not recordings.
- **Re-dressing an approved master:** `m:ScaleTo(1)`, swap Shirt/Pants/accessories, `m:ScaleTo(scale)`. Shoes and accessories scale with it.
## Found 2026-12-23 (One More Second V1)
- **A BillboardGui taller than the picture is not drawn at all.** A headlamp glow sized for a wide shot vanished in the close-up; size it per shot (2.6 studs wide, 1.5-2.3 close).
- **Soft glow on a billboard = many thin layers** (16 discs, each a little bigger and fainter). Three or four layers show as rings; Neon balls read as bubbles.
- **A flat white (or black) frame stops the recorder** ("blank frame: is a window covering Studio?", grey spread under 4). A cut on white is made in the edit (`fade=...:color=white`), with only a light pulse in the scene.
- **`rec_gate.py` counts frames from `--from` / `--to`.** Without them even a 4-second recording is treated as a long one and blocked.
  Before zaiyh's yes to the first clip the limit is one clip of 450 frames (15 s): cut the first clip at a shot that ends before frame 450. Two pieces to get past it is dodging the rule (Asleep First, 467 frames, 2027-01-02).
- **`tech_check.luau` needs the video as the third argument** (`run_luau.py scripts/roblox/tech_check.luau 600 projects/<video>`); without it the result is written to whichever gates.json was touched last.
- **A grade can be tried without recording again:** record once with `REC_POLISH=0`, then run the recorder's own `polish()` on those frames (`projects/one-more-second/studio/regrade.py`, `try_grade.ps1`). A graded pass is 5.7 s a frame on this PC, a raw one 1.7 s.
- **The grade changes the pop count.** A raw recording passed video_check with peaks of 23-24 (limit 25); the brighter grade added about 15% and made 4 pops. Keep raw peaks under 20 (`studio/diffs.py <frames> a b` prints them).
- **Tight inserts pop from body travel, not from the hand.** A torso sliding 0.7 stud through a waist-size insert and stopping dead gave 25; arriving before the cut and settling with a slowing slide gave 17. Slowing the arm alone changed nothing.
- **`Act.apply` BT / HT positive turn the body or head to its LEFT** (measured: BT 25 gave torso yaw -25).
- **tune_search is slow on this PC** (160 tries on 6 full-size stills is about an hour). Use 6-30 tries with `--start`, and tune on frames from the real shots: the six gate stills and the shots scored differently (crushed blacks 4.5 on stills, 2.7 on the recording).

## Found 2026-12-23 (One More Second scene 2, corridor)
- 9:16 frame width is about 0.37 x distance at fov 36-40: a full body needs 12+ studs, a face plus a hand prop about 8, and a "wide" at 15 studs shows only 5.5 studs across. Check the room has that depth before writing the lens into the plan row.
- A person holding a door that swings: place them from the hinge (hinge + leaf direction x 5 studs, plus a step into the room). A straight lerp between the open and shut spots walks them through the leaf.
- Someone slipping through that doorway curves away from the door-holder and clears the frame post: ease the sideways move as the square of the forward move.
- rec_gate accepts an older overlap_check PASS made on another shot file. Run overlap_check on the new file and read the log before the recorder starts.
- A prop held for a press is laid face-up in the open hand and tilted about 40 degrees to a lens 1.5-2 studs above chest height; held upright facing the actor, the lens only sees its back.
- PowerShell: [IO.File]::ReadAllText needs a full path (the .NET current folder is not the Set-Location folder).

## Found 2026-12-23 (One More Second: zaiyh rejected the run/walk and the faces)
- **The Old Souls run and walk are not Mixamo clips.** They are the classic R6 swing pushed far: straight limbs, opposite arm and leg, the body pitched forward, a bounce each step, limbs snapping to the ends of the swing. Measured off `reference videos/old-souls.mp4` (57-60 s, 102-104 s, 158-160 s): run = legs about +-60, arms about +-70, lean about 20, about 1.5 cycles a second, airborne at full split; walk = legs about +-38, arms about +-30, lean about 5, about 0.8 cycles a second. `projects/one-more-second/studio/gait.lua` (`gait(rig, "run"|"jog"|"walk", t, opts)`) builds it on the R6Actions channels; `gait_test.ps1` plays it as consecutive frames for the side-by-side.
- **A bare BF tips these rigs BACK.** Measured on the OMS cast: `RootJoint C0 = rest * Angles(-rad(BF), 0, 0)` with BF +20 puts the head 0.47 studs BEHIND the root. R6Actions' "BF = lean forward" only holds on its legs-free path. The old runs used `pose(r, { BF = 16..24 }, true)` over the Mixamo clip, so every runner leaned back. A forward lean under a walk or run is a NEGATIVE BF, with the lean added to both hips to bring the legs back under the body.
- **Emotion faces must redraw the eyes.** The Eyes Down `Eli_shocked2` / `worried2` kept his half-shut eyes and only added dots and a mouth: in a close-up he looked bored. `oms_faces.py` paints skin over brows, eyes and mouth and draws them new (wide whites, small irises, brows, open mouth, gritted teeth). Eyes go LOW on the face (y 372 of 700) so a catalog fringe does not cut them.
- **`upload_image` only takes http URLs.** Serve the folder (`python -m http.server 8777 --bind 127.0.0.1 --directory <folder>`), upload `http://127.0.0.1:8777/<file>.png` (`oms_faces_upload.py`), then stop the server.
- **A new face texture renders blank grey on the first frames that use it** when only its id string was preloaded. Hold every face in a Decal in the place and `PreloadAsync` the Decal instances (`preFaces()` in OMSGateStills.lua) before the first frame.
- **Studio behind another window records flat frames** ("blank frame: is a window covering Studio?"). Bring the open Studio window forward with user32 `ShowWindow` + `SetForegroundWindow` on the RobloxStudioBeta process's MainWindowHandle (never the Start menu). A lens placed inside a wall gives the same error.
- **Thin white ruler lines / an outline over floors and walls in recorded frames** (Streetlight, 2026-12-25) are not the
  set: Studio's `CoreGui.DraggerUI` draws them over whatever the mouse pointer rests on. `studio_rec.py` hides it with a
  RenderStepped listener for the whole run (once per frame was not enough: Studio redraws it before the capture). **A face blurry on its first frame**: Studio shows a low-resolution copy first. The shot file adds
  ` newface` to its frame info the first time a shot shows a face, and the recorder waits (see `build_v2.py`).
- Studio's MCP id can change without a restart (the connection resets): check the place and the set's part count
  before writing into the new id, and take `REC_STUDIO` from the environment, never written into a script.
- **zfight is scanned only in the first shot of a range that uses each set** (Asleep First, 2027-01-02): a long check-only passed while s15 and s16 failed alone, because a shot hides or recolours walls. Run `--check-only` per shot before recording; recolour a wall together with its neighbours.
- **"Glitching walls" has five causes** (Streetlight, 2026-12-25): overlapping faces (zfight_scan),
  open slits of 0.01-0.2 between two panels (a z-fight scan cannot see them: compare panel edges), `Glass` material that
  bends what is behind it at the pane's edge (use SmoothPlastic, 0.94 clear, when a face sits behind it), Studio's own ruler,
  and **late reflections on `Metal`**: the picture of the surroundings that metal reflects is refreshed many frames late, so
  a sign and 336 plates went blue, brown, gold inside one shot. Indoors set `Lighting.EnvironmentSpecularScale = 0` for that
  mood (`build_v2.py`). flicker_check does NOT see this one (it ignores smooth colour changes): put frames f0, f0+2, f0+15 and
  the last frame of every shot with metal in it side by side.
- **A cut time between two frames shows the old shot for one frame** (Streetlight: 27 of 64 cuts). 2.11 s is frame 63.3, the
  cut list says 63, but 63/30 s is still before the cut. The shot file must pick the shot at `T + 0.5 / FPS` and hold T at the
  shot's start (`build_v2.py`). cut_scan calls it "late cut"; run it on a few stills around every cut BEFORE the long recording.
- **A test position left in `_G` overrides the scene file.** Preview tools that set `_G.B3` or `_G.CAM3` must clear it when they end: on Class Photo a leftover `_G.B3` put the boy somewhere else in two captures, one of them reviewed (2026-12-26). `projects/class-photo/studio/stills.py` clears them before it captures.
- A standing child cannot pat a desk: the arm is one rigid block (1.5 studs) and the shoulder sits under 1 stud above the desktop, so the arm lies nearly flat and reads as pointing from every side (Class Photo s3, four failed reviews, 2026-12-26). Compare shoulder height with the surface before planning a hand-on-surface shot.

## Flat pictures: count the shadow lights first (Memory Shop, 2026-12-26)
List every Light near the set with its `Shadows`. Seven of eight were off, so no grade gave depth. Seen on stills of one shot, not yet in an approved video: one PointLight with
Shadows on, placed behind the people; ambient about 25-35; EnvironmentDiffuseScale 0.15; faces lit by a shadowless PointLight, range 9. A shadow SpotLight on a face left streaks, and a shadow
PointLight in front left square edges on skin.
- A lamp shade with black blocks or speckle is catching its own shadow: CastShadow off on every part of the lamp, and if specks stay, Shadows off on the bulb and a short Range (7-8).
- The shadow light for backs and cloth: a PointLight with Shadows on, on the lens side and about 6 studs up. A SpotLight there left a ragged weave on flat cloth, and a light skimming along
  the surface left stripes. Specks on hair and neck: CastShadow off on the hair accessory (Memory Shop s52).

## Flicker in rooms with a swinging lamp (Memory Shop shed, 2026-12-27)
- video_check only sees whole-picture jumps. Floor flashes, ridged lines on cloth and a pose that snaps in one frame pass it: compare each frame with the average of its two neighbours, shot by shot, and look at the highest scores at full size.
- A shadow lamp that swings makes flat surfaces shade themselves: CastShadow off on the floor boards, the slab UNDER them, ceiling, beams and inner walls; the outer shell keeps casting so no daylight leaks. Bikes and people still cast.
- Ridged lines on a sleeve: CastShadow off on the whole character except the legs, which keep the shadow on the floor.
- Wood at a low angle under a lamp flashed for single frames; WoodPlanks, darkened to match, did not.
- A held prop goes dark as it turns: a small shadowless light on the lens side. A gait starts and ends through its `k` weight, never by switching clips in one frame.
- shot_mix.luau reads the build Studio loaded last: run overlap_check first after a rebuild.
- Tiled recording smudges walls: the soft shading (ambient occlusion) of the last camera tilt stays on the next one for over a second, as a jagged dark patch. Waiting 0.4 s does not clear it. In the shot file's `M.tile`, look 85 degrees away for 4 renders, then at the tile (Candles s2, 2026-12-27).

## Found 2026-12-28 (scene match test)
- Blender mesh into Studio with no import: vertices as text, `AssetService:CreateEditableMesh`, `CreateMeshPartAsync` (`library/scene-match/`). 22 models in about 2 s. They vanish when the
  place is closed, so the data stays in the place and is rebuilt. A StringValue holds under 200,000 characters.
- After a clip preview, `Motor6D.Transform` can keep the old pose although it reads as zero, and code poses on C0 look wrong. New Motor6Ds and a new Animator fix it.
- A Studio crash or crash save can store the place with test lighting on. Keep the place's own light in attributes, as `M.look` does, so it can go back.
- Painted models (point colours) go into Studio through `library/mesh/`: `EditableMesh:AddColor` + `SetFaceColors` keep the paint. A 376,000 triangle creature in 62 meshes builds in about 2.5 s.
- A face that points inward looks fine in Blender and is a hole in Roblox. Check the signed volume of each closed mesh is above zero.
- A blank .rbxlx opens as a place, but with `GlobalShadows` off and `LightingStyle` Soft. Set shadows on, Realistic and `PrioritizeLightingQuality` first, or everything looks like flat shiny plastic.
- Slate on a painted skin, with the part colour just off white, reads as hide; SmoothPlastic reads as wet plastic.
- An R6 model's pivot is not at its root part: move `HumanoidRootPart.CFrame`, not `PivotTo`, to stand it on the ground.
- Set `Camera.Focus` with `Camera.CFrame` in Edit mode. Without it Studio re-aims at the old focus a moment later. Roll is still stripped when the type falls back to Fixed: check it in the capture, not by reading it back in the same call.

## Found 2026-12-29 (My Dad Is The Monster, whole timeline)
- A prop joined by colour is measured as ONE box: a sofa's box is solid from arm to arm, so everyone sitting on it "fails" overlap_check. Put `"_split": true` in the
  prop's `_rbx.json` and push it again with `push_glb.py`: one MeshPart per loose piece. Same picture, true boxes.
- Children (.78 scale) posed at adult height float. `R.ground(rig, hop, set)` in `projects/monster-dad/studio/Rig.luau` drops the lower foot onto the set for any body size.
- Run `support_check.py` (same folder) before recording: what is under each person, in every frame. People meant to be off the ground are listed by name with the reason.
  It also measures the underside of the legs, because a seat holds the thighs and not the feet.
- Fix seats and hand-holds on stills before the first full check run. A full run is about 10 minutes, one shot is seconds.
- **Studio grew to 17 GB and checks failed with "Unable to add new triangle" or empty results.** Cause: an EditableMesh is never freed, and the 62-mesh monster was rebuilt for
  every scene. `library/mesh/PaintedMesh.luau` now builds a model once per session and copies it. An empty check log means Studio broke, not that the scene is bad: look at its memory first.
- A new face in `Faces.luau` shows as a BLANK face until the cast is rebuilt (`reopen.py cast.luau`): the plates are made with the cast.
- A costume hung up as a prop goes outside `workspace.Actors`, or tech_check asks it for a face. For a limp look, scale its parts and their weld offsets to half depth.
- When a two-bone arm cannot reach its target the hand stops short, and whoever sits in it sinks or floats. Moving the giant's head moves the shoulder: re-run `support_check.py` on that shot.

## Editor marker in the recording (My Dad Is The Monster, 2026-12-29)
- A white dot with thin axis lines near the top left of recorded frames is Studio's own guide (`CoreGui.DraggerUI`), not part of the scene. Moving the mouse away and clearing the selection did not
  remove it. Hiding it once was not enough either: it came back in a later frame. `studio_vrec.py` now hides it on every render step and shows it again afterwards. Nine test frames came out clean.
- Parked people keep the last pose they were given, and it leaks into their next shot. Put them back to a plain stance when they are parked (`R.at` in `projects/monster-dad/studio/Rig.luau`).
- White stones under a story lamp burn: s20 fell from 28% to 0.2% burnt white with the lamps cut from 1.6 and 3 to 0.3 and 0.7.

## Saved from hidden Graphify notes (2027-01-01)
- A low lens sees the top edge of built sky walls: put a lid just inside them (`sky.luau`, SkyLid).
- Night shots: a black point of .218 in the grade turned faces black, .10 worked (Monster Dad, 2026-12-29). Judge night stills in the final grade.
- A seated person whose root is anchored must be put back in place every frame. A rope or pole close to the lens ruins the shot: hide it or film from the side.

## Holes in Blender props (F Class city, 2027-01-01)
- **Looks like:** a window with no glass, a shutter with no front, roofs you can see through. Studio does not draw the back of a face.
- **Cause:** `recalc_face_normals` guesses on boxes made of loose faces and on thin open sheets. 20 to 40% of many city models was inside out; also the parents' curtain, the hall napkin and a chair back.
- **Fix:** `fclass_kit.obj(..., keep=True, out=True)`: flat and loose faces stay as wound, a piece seen mostly from behind is turned round. Not for caves (seen from inside).
- **Check every new kit before `to_studio.py`:** `blender -b <file.blend> -P scripts/blender/props/inside_out.py`. A few percent on cloth edges is normal.

## Painted meshes with real surfaces (2027-01-02)
- A SurfaceAppearance hides a mesh's own corner colours. Fix: `AlphaMode.Overlay` and a ColorMap that is black with alpha = darkness. It then shades the mesh's colours. Code: `library/mesh/Surface.luau`.
- One tiling picture per surface (wood, stone, slate ...) with a bump picture serves every model. Wood grain follows the beam: `scripts/blender/props/old_town.py`.
- `flicker.py` sees only block parts. For meshes: `projects/f-class/studio/mesh_flicker.py`. Its control must be caught or the result does not count: two identical plates in one place do not flicker, two different ones in one plane do.

## Studio update to 751, restart, two windows (2027-01-02)
- **Old places change colour.** Opening one adds a `ColorGradingEffect` with preset Retro: that IS the old look. Code that switches off all post effects turns it off and nights go black. Keep it on (F Class: `setkit.luau`, `World.luau`), or choose Default on purpose and relight (Asleep First does).
- "Out of date" on a second window: two versions were installed and the .rbxlx link opened the old one. Save, close, run `RobloxStudioInstaller.exe` in the version folder: it updates and fixes the link. The "Restart to update" button did nothing.
- Before closing: `inventory.py`, `save_place.ps1` (a big place takes over a minute), `place_file.py`, all in `projects/f-class/studio`. After opening: `fresh.py <place>`, `push_props.py` for the trees, `cast.py build` (code-made badges come back blank), then `build_world.py` per set. Mesh, picture and surface DATA survive in the file; the meshes made from it do not.
- **Two windows:** copy the place under another name, set `STUDIO_PLACE=<name>` for the scripts, `fresh.py <name> lean`. About 3.8 + 3.1 GB. Undo history fills memory: `ChangeHistoryService:ResetWaypoints()` after big builds. Under 2 GB free: close the second.
- **A minimized Studio draws nothing:** pictures come back blank. `scripts/roblox/studio_behind.ps1` puts the windows behind everything else, open.
- Thin white lines round a house in a still = Studio's outline of what is under the mouse, not the set.
- **Rolled lens, Edit mode (2027-01 Studio update):** a rolled camera is put upright again after about 0.6 s whatever CameraType or Focus order (measured on F Class). Stills: shoot upright, turn the picture afterwards (`tilt` in `projects/f-class/studio/rough.py`). Not solved yet for the recorder.
- **Undo list fills RAM:** dressing and moving sets in Edit mode grew two Studio windows until 0.4 GB was free; `projects/f-class/studio/tidy.py <place>` empties it (gave back about 3 GB each time). Run it between batches.
- **Sun on a falling arm (F Class s4):** limbs that tip flat into a window beam burn white for 2-3 frames; stills before and after look fine. Put a shadow-casting part outside the window on the line to the sun (`Lighting:GetSunDirection()`), and give the face a small fill.
- **Neon reads far brighter than its colour:** (172,156,222) came out pure white, (122,108,198) a pale pink. Measure the picture.
- **Slide that the camera check can read:** move lens and aim the same way. An orbit shifts near and far opposite ways and the number can come out with either sign.
- **Never stop a recorder run half way (2027-01-02).** The record button is a toggle: a stopped check left Studio recording for 14 minutes, and the next run's start and stop were swapped (a .3 s file, `IndexError` in `pair`). "no recording appeared" with `VideoScreenCaptureService Start failed` in Studio's log (`%LOCALAPPDATA%/Roblox/logs`) is something else: Studio's recorder refused to start; it came with drive C under 4 GB free and went away at 9 GB, with Studio still open: free space on C first. Studio's test pictures pile up in `%LOCALAPPDATA%/Roblox/tmp-capture-storage`, and each Remotion render leaves a 1 to 3 GB `remotion-webpack-bundle-*` in the temp folder (use `scripts/final_render.py`, which removes them). Since 2027-01-02 the Videos and Downloads folders on C are links to drive D. Write frame numbers out in the record command: behind shell variables the gate takes it for a whole video.
