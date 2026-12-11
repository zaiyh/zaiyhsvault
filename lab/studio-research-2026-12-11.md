# How good Roblox Studio videos and builds are made (web research, 2026-12-11)

zaiyh asked for this after the underground-village attempts kept missing Old Souls quality.

## What the good builders do
- **Props are meshes modelled in Blender with bevelled edges**, not Studio parts and not AI meshes.
  The soft rounded edges on Old Souls' cots, beds and tables are bevels. Settings from "Realism 101" (DevForum, 2025):
  bevel small with 4 segments (realistic) or larger (stylized); mark sharp/seams; join; Shade Auto Smooth; apply scale;
  Merge by Distance; recalc normals; export FBX at scale 0.10, "FBX All", Apply Unit off; in Studio untick "Rescale if too large".
- **Detailed props get a SurfaceAppearance** (their own baked texture). Walls and floors get tiling materials or MaterialVariants
  (Roblox docs, "3D art and Studio").
- **Greybox first, then detail.** Lay the set out in plain grey, check the camera positions, then build detail only where the camera looks.
- **Lighting**: Future technology, DepthOfField, bloom. Build first, light after, then fix what looks off.

## Render and record settings (Roblox staff DevForum post)
- Studio settings, Rendering: Editor Quality 21 **and Mesh Detail Level at its highest** (the post says Level00; in this Studio the enum runs DistanceBased, Level01-Level04, and it was DistanceBased; set to Level04 on 2026-12-11).
- Record with OBS: NVENC H.264, CBR 20000 kbps or more, mkv with auto-remux to mp4.

## The "In This Town" Claude workflow (the skill we trimmed came from this)
- Claude Code builds the whole town through Studio MCP: grey layout first, then a detailed build from very specific descriptions.
  Low sun for long shadows, dynamic camera, screen recorder, captions in the edit. Its look is part-built, not Old Souls level.

## Studio AI tools: limits
- generate_mesh: default 10000 triangles; a selected Part sets its bounding box. Fine for background clutter.
  zaiyh rejected it for hero props. generate_material uploads can sit in moderation, so they render blank.
- An agent is "a fast scripter and a patient level builder" but its models come out blocky; detailed assets need a real modelling tool.

## Why our attempts failed
1. We tried to get quality from AI scenes, AI meshes and random store models. Good builds come from bevelled Blender meshes plus
   good textures, and we have headless Blender and the roblox-3d-model upload path already.
2. Hard-edged Studio parts read as toys; Old Souls' props are bevelled.
3. No greybox and camera check, so we dressed areas the camera never sees.

## New plan
1. Studio: Mesh Detail set to Level04 (done); Lighting Technology must be checked by hand in Properties (scripts cannot read it).
2. Prop library in Blender, built once and reused across videos: bevelled, textured, uploaded as Models. Start with one hero prop
   (the wheelbarrow) and compare it with Old Souls before making more.
3. Each set: greybox and camera positions approved, then dress only what the lens sees with library props.
4. Record live at 30 fps (Studio + OBS settings above), cut to the voice.

Sources: devforum.roblox.com/t/realism-101-building-in-roblox-using-blender/4081400,
devforum.roblox.com/t/tips-for-capturing-high-quality-screenshots-and-videos-in-studio/2723897,
create.roblox.com/docs/art/overview-studio, videohighlight.com/v/qGhhl_mp5Pk,
devforum.roblox.com/t/assistant-updates-mesh-generation-new-mcp-server-tools-screenshot-tool-and-more/4527258,
meshy.ai/tutorials/roblox-mcp

## Looking past the tutorials (zaiyh: "channels like Old Souls don't give up the sauce")
- A whole wave of Roblox story Shorts is not made in Studio at all: stills from an image model (Nano Banana) with a fixed
  "Roblox style lock" line on every prompt and a character sheet per character as reference, animated with a video model
  (Veo, Kling start/end frames, Seedance), then voice, captions, music. Sources: hohjd.com/guides/roblox-story,
  varg.ai/how-to/skills/want-true-story-cartoon-short, lilys.ai/notes/1143535.
- This fits everything we measured on Old Souls (30 fps, almost no held frames, real parallax on push-ins, soft bevelled
  props, ~1 s shots) and zaiyh's "he uses AI to make all these". We never tested it; we assumed Studio + AI props.
- Tells to check on Old Souls frames: details drifting between shots (outfits, props), garbled text/signs, objects
  morphing mid-move, impossible physics.
- Test: one 5 s Seedance clip of Riko in the village (vidIQ quote 125 credits; account had 3 on 2026-12-11).
