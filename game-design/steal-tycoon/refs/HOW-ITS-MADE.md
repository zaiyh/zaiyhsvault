# How steal games are made: tools and workflow (research 2026-12-18)

**Sources:**
- Web search.
- Descriptions of 22 YouTube how-to videos.
- 12-frame storyboards of 11 of them.
- Epic's UEFN MCP docs.

YouTube transcripts were blocked, so I couldn't read what was said. I read the descriptions and frames instead.

**Proven** = Epic docs or what's on screen in the videos. **Claimed** = vendor pages or social posts.

## 0. Big context
- **Fortnite STB is an officially licensed port of Roblox Steal a Brainrot** ([Beebom](https://beebom.com/robloxs-steal-a-brainrot-delivered-a-2025-masterclass-in-player-engagement-and-gave-uefn-a-second-wind/), [Wikipedia](https://en.wikipedia.org/wiki/Steal_a_Brainrot)).
  - That's why it can copy the Roblox models and look one-to-one.
  - We can't.
- **The brainrot characters themselves come from AI-generated memes** ([Malaysian Reserve, Dec 16 2026](https://themalaysianreserve.com/2026/12/16/robloxs-new-ai-game-tool-pits-quality-against-quantity/)).
- **STB is built by a team.** FeRinS thanks "our insane team" and was hiring a level designer to lead in-game events ([FeRinS on X](https://x.com/FeRinS_FN)).
- I found no interview on their exact tools.

## 1. Code: Claude through Epic's official UEFN MCP (proven)
- **What it is.** Epic shipped UEFN MCP on 2026-08-20. Claude Code (or Cursor or Codex) drives the editor ([Epic docs](https://dev.epicgames.com/documentation/fortnite/uefn-mcp)). It can:
  - write and compile Verse
  - place and configure devices
  - edit Scene Graph
  - start a play session and read the Verse output and client log
- **Tutorials.** Epic's learning library has "Build a Playable Fortnite Game with AI: UEFN MCP, Claude Code, and Verse" ([Epic](https://dev.epicgames.com/community/learning/tutorials/Le0lK/build-a-playable-fortnite-game-with-ai-uefn-mcp-claude-code-and-verse), [video](https://www.youtube.com/watch?v=NVCOFI3NIcE)). [Another video](https://www.youtube.com/watch?v=UCYlk6Gpn8w) covers connecting Claude Code.
- **Claimed:** "Claude + Native UEFN MCP Server just built an entire Steal the Brainrot System": Verse, bases and devices, ready to play ([X post, unverified](https://x.com/GhostUEP/status/2090736823928558072)).
- **Community kits:**
  - a free Claude Code kit for UEFN with agents, skills and recipes ([GitHub](https://github.com/mimmo-the-root/UEFN-dream-bot-team))
  - UEFN Central, a paid Verse generator that runs on Claude ([uefncentral](https://uefncentral.com/best-ai-tool-for-uefn))
- **Roblox side:** creators connect Claude to Roblox Studio the same way. Examples:
  - [Yxii](https://www.youtube.com/watch?v=vIWZkalrdD8): "Claude wrote every script, ForgeGUI made every model, icon, sound"
  - [TheDevKing](https://www.youtube.com/watch?v=BuoqRmzTtRI): a full course
  - AI comparison videos for making Steal a Brainrot: [RoDev](https://www.youtube.com/watch?v=uzOyfbTUyFk), [Crazy Cat](https://www.youtube.com/watch?v=1IhNWxIOi0I)
- **Templates are sold everywhere:**
  - [Delta UEFN STB template](https://www.youtube.com/watch?v=d3comxSGruk), with characters set up in Blender and imported
  - free ones from ZuthoZ and Kaolin
  - [Davhy's paid course](https://www.youtube.com/watch?v=yMncZxiCRJo)
- **We already have this.** This session has the UEFN MCP connected (unreal-mcp). Its toolsets include:
  - Verse source and compile
  - creative devices
  - static and skeletal mesh import
  - texture import
  - **UMG Widget Blueprint editing**
  - MVVM / Verse field bindings
  - render-to-image
  - viewport capture
  - Fab library
  - play sessions
- **Two rules stay:**
  - I never send input to the Fortnite client. The toolset has an InputToolset that presses keys in a running game, and I won't use it.
  - I don't start Launch Sessions without zaiyh.

## 2. Models: AI 3D generators, then Blender cleanup (proven by videos, details vary)
- **The tools people use:**
  - Meshy: "Meshy 6 geometry + Meshy 7 texture"
  - Tripo: listings literally prompted "make it look like Steal a Brainrot from Roblox", including voxel versions
  - Roblox's own Cube 3D
  - Customuse, which won a sponsored 3-way test vs Meshy and Tripo ([CallMeDogey](https://www.youtube.com/watch?v=C37zsRbmYTQ))
  - ForgeGUI
  - **Claude writing Blender Python for low-poly models** ([kel, 202K views](https://www.youtube.com/watch?v=gNSS5lu4Lj0): ChatGPT for the idea, then Claude building a stylised low-poly creature in Blender)
- **The catch: raw AI meshes are huge.** One test showed 1.7M faces where a game needs about 4K ([noixz](https://www.youtube.com/watch?v=vRhX4GFYqP8)). Every serious workflow decimates or remeshes in Blender, re-UVs, and bakes or paints colour.
- **The STB template video shows the steps:** Blender rigging of the characters (simple skeleton), then FBX into UEFN as skeletal meshes so they can idle-animate ([Delta UEFN](https://www.youtube.com/watch?v=d3comxSGruk)).
- **Cost and licence** ([3D AI Studio prices, Nov 2026](https://www.3daistudio.com/3d-generator-ai-comparison-alternatives-guide/ai-3d-generator-pricing-compared), [Tripo blog](https://www.tripo3d.ai/blog/meshy-capabilities-and-commercial-terms)):

| Tool | Free tier | Paid | Notes |
|---|---|---|---|
| Meshy | Free models are CC BY (credit needed), and downloads are limited | Pro about $20/mo, with ownership listed at Premium ($40/mo) | Not checked live |
| Tripo | Free output is non-commercial | Pro about $19.90/mo | Not checked live |
| Hunyuan3D (Tencent) | Open source, free on your own GPU | - | Regional restrictions reported, details unclear |

- **What our PC can run:**
  - zaiyh's GPU is an RTX 5070 with 12 GB.
  - That's enough for the Hunyuan3D shape step, but probably not its full texture step, which reportedly needs about 16-21 GB. I haven't tested it.
  - We also have Hi3DGen on a free HuggingFace Space, already in our roblox-3d-model skill.

## 3. GUI: AI-made icon images, put together in the engine (proven)
- **Roblox: AI image tools make the pieces.** ForgeGUI is the most common one ([RoBuilder, 229K](https://www.youtube.com/watch?v=7U0IwCP6jBs), [DitchyDevelopments](https://www.youtube.com/watch?v=DBC6FsdvP-M), [Developer Dank](https://www.youtube.com/watch?v=i5sldtdF8m0); it's a paid sponsor in several videos).
  - The exact prompt style from DitchyDevelopments: *"Cartoony Roblox UI button background, chunky glossy plastic red rounded square, thick black outline, front-page simulator style, transparent background"*. They use the same pattern for the shop basket, VIP crown and other icons.
  - The PNGs are then assembled into frames and buttons in Studio.
- **Hand design in Figma:** Kek's 42-minute tutorial builds cartoony yellow item cards with thick outlines and gloss, then exports the PNGs ([Kek](https://www.youtube.com/watch?v=z16zs2v-FNI)). [slinkygood](https://www.youtube.com/watch?v=WWDQa8J4WpM) does the same with an AI prompt plus Figma.
- **UEFN: UMG Widget Blueprints with imported textures, bound to Verse.**
  - Examples: Mango UEFN's [custom currency UI](https://www.youtube.com/watch?v=PgNOnVzoVLg) and [best practices](https://www.youtube.com/watch?v=7fdcnSO4wVY): Verse bindings, anchors, animation, controller support, texture settings.
  - Epic's [Custom Buttons](https://dev.epicgames.com/documentation/fortnite/custom-buttons-in-fortnite) page: click fires a Verse event, with animated button materials.
  - Premium-shop UI kits are sold ([Bender Assets](https://www.youtube.com/watch?v=tMGswkP--7w), [UFEN WAY, free](https://www.youtube.com/watch?v=15aTTFHwWrE)).
  - Known 2026 problem: controller navigation on UMG widgets added by Verse ([forum](https://forums.unrealengine.com/t/widget-blueprints-added-through-verse-cannot-be-navigated-on-controller/2711780)). Mango's best-practices video has a controller-support chapter.
- **Monster portraits in panels** (like STB's LEVEL UP panel) are renders of the 3D models.

## 4. The stack I recommend for us

| Job | Tool | Cost | Why |
|---|---|---|---|
| Verse code, devices, placing, UMG widgets, imports | Claude Code + UEFN MCP (already connected) | already paid | Epic's official route; the same thing the "built STB with Claude" posts use |
| Monster concept art | AI image generation (our pipeline) | free / existing | Creepy-but-bright style sheet first |
| 3D monsters | **Option A, free:** Hi3DGen (HF Space) or Hunyuan3D shape on our GPU, then Blender decimate to about 3-8K tris, UV, paint colour, simple rig | free, slower | Already in our roblox-3d-model skill |
| | **Option B, paid:** Meshy Pro (about $20/mo) for mesh and texture, then the same Blender cleanup | about $20/mo | Faster, better textures; check the licence before using |
| Blocky or voxel monsters | Claude writing Blender Python (kel's method) | free | Steal An Egg proves voxel art sells |
| GUI pieces (buttons, frames, icons) | AI image generation with the "glossy, thick black outline, simulator style, transparent background" prompt style, or drawn by code, cleaned in Python | free / existing | The same method as ForgeGUI users |
| GUI assembly | UMG Widget Blueprint via MCP, with buttons wired to Verse | free | Must pass a controller test |
| Portraits | Blender or UEFN render of each monster | free | Same as STB |

## 5. What this changes in the plan
- Step 1, the style test, becomes:
  1. 3 creepy monsters through Option A.
  2. Import into UEFN via MCP.
  3. Render with our RenderToolset next to an STB frame.
- Step 2, the GUI test:
  1. Make the button and frame PNGs.
  2. Build one UMG panel via MCP.
  3. zaiyh checks it with mouse and controller in a private test session that he starts.

## Not verified
- I didn't hear the audio of any video; transcripts were blocked.
- Vendor prices are from third-party pages from November 2026.
- I haven't checked the Meshy and Tripo licences live.
- I haven't tested Hunyuan3D on the 5070.
- The "Claude built STB" claim is one X post.
