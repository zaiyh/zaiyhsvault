# V2 research (read 2026-12-26)

Labels are about the finding: VERIFIED = read on an official or primary page. REPORTED = from a search summary, press or vendor text. ASSUMPTION = our inference, not tested. "Change" lines are always our own recommendation. Nothing here was run in Studio or Blender.

## 1. Animation and film

Source A = Lasseter, 1987: https://courses.cs.washington.edu/courses/cse458/26au/resources/lasseter.pdf

- **One idea at a time.** The eye goes to movement in a still scene and to stillness in a busy one. Change: each shot names one thing to see; everyone else is toned down, not frozen. VERIFIED (A)
- **Silhouette.** Action in front of the body disappears; action to the side reads. Change: turn the R6 body so the working arm leaves the torso outline; check each key pose as a flat black shape. VERIFIED (A)
- **Thought before action.** Eyes or head lead, then the body; looking at an object prepares the viewer for the reach. Change: every action is planned as notice, decide, act, react. VERIFIED (A)
- **Timing gives weight.** Heavy things start and stop slowly; a body leans before it rises and bends before it lifts. Change: each prop gets a weight class that sets lead-in and settle time. VERIFIED (A)
- **Overlap, no twins.** Parts should not start and stop together, and matching arms look dead. Change: offset arms, head and torso by a few frames; continue past the main stop. VERIFIED (A)
- **Expression timing.** A face change is lost inside a big move. Change: swap face cards before or after the move. VERIFIED (A)
- **R6 acting.** With no elbows, knees or fingers, acting must come from lean, head, spacing, speed and face. ASSUMPTION (from A)
- **Cut for feeling first.** Murch ranks emotion, then story, rhythm, then where the eye is looking, above spatial continuity. Change: pick cuts in that order, and note where the eye is at each cut. VERIFIED https://sciencepolicy.colorado.edu/students/fysm1000-01/murch_2001_pp5-26.pdf .
- **Colour script.** Pixar plans colour by emotion across the film before lighting shots. Change: one strip of colour swatches per story, approved before sets. REPORTED https://khanacademy.org/partner-content/pixar/art-of-lighting/introduction-to-virtual-lighting/v/master-light
- **Shot lighting.** Light directs attention, adds depth and dims distracting backgrounds; a small back light separates the subject. Change: check in greyscale that the subject is the strongest contrast; every key light has a visible or implied source. REPORTED https://www.khanacademy.org/computing/pixar/art-of-lighting/introduction-to-virtual-lighting/v/shot-lighting
- **Story reel first.** Drawings timed to temporary sound are judged and revised before animation. Change: a cheap timed reel with the real voice comes before set detail. REPORTED https://www.khanacademy.org/partner-content/pixar/storytelling/storyboard-your-film/v/pitching4
- **Props carry story.** Placement should say who lives there; viewers work out what happened from what is left behind. Change: each set lists three pieces of evidence, not just "more detail". REPORTED https://www.khanacademy.org/partner-content/pixar/sets/sets1/v/sets-1 and https://www.gdcvault.com/play/1012647
- **Design for sound early.** Randy Thom: plan sound while writing and staging, hear through a character, and leave gaps in speech for sounds. Change: the shot plan has a sound column and at least one planned quiet moment. VERIFIED http://www.filmsound.org/articles/designing_for_sound.htm
- **Phone safe area.** Google's vertical ad template keeps key content clear of the top 288, bottom 672, left 48 and right 192 px of 1080x1920. VERIFIED for ads https://services.google.com/fh/files/misc/universalsafezones-youtube.pdf . Using that box (x 48-888, y 288-1248) for faces, captions and evidence in normal Shorts is a cautious ASSUMPTION.

## 2. YouTube Shorts

**What YouTube says**

- **Signals.** Shorts are ranked on performance and viewer taste: choosing to watch or not, average view duration, average percentage viewed, likes and surveys. No preferred format or posting minimum. VERIFIED https://support.google.com/youtube/answer/11914225?hl=en&co=YOUTUBE._YTVideoType%3Dshorts
- **Views changed.** Since 24 August 2026 a view counts from the first frame; the older, stricter count is "engaged views". Change: never compare public views across that date; use engaged views. VERIFIED https://blog.youtube/inside-youtube/engaged-views-youtube-explained/
- **Openings.** YouTube's April 2025 guide says to capture attention in the first few seconds. It gives no exact second and no formula. VERIFIED https://blog.youtube/creator-and-artist-stories/your-guide-to-getting-started-with-youtube-shorts/
- **Each upload is judged separately**; the Shorts feed may favour recent ones. VERIFIED https://support.google.com/youtube/answer/16559651?hl=en
- **Over one minute, any active copyright claim blocks the Short worldwide.** Change: most of our lengths are exposed, so record a licence for every sound and check claims before release. VERIFIED https://support.google.com/youtube/answer/15424877?hl=en
- **Repeated templates can lose monetisation.** Same situation with the same outcome is named as a violation; recurring characters with distinct stories are allowed. Change: compare each premise and ending with our earlier videos. VERIFIED https://support.google.com/youtube/answer/1311392?hl=en

**Creator opinion, even when YouTube hosts it**

- One second to hook, then shock, intrigue, satisfy: this is creator Jenny Hoyos, not YouTube policy. VERIFIED as her opinion https://blog.youtube/creator-and-artist-stories/youtube-shorts-deep-dive/

**Folklore: no official source found**

- A 60-70% "viewed" pass mark, a magic length, a best posting hour, cuts-per-second rules, channel "punishment". Change: remove any gate built on these.

**Workflow result.** Frame 0 shows the event, the first line gives its personal cost, and the ending answers it (ASSUMPTION, consistent with the signals). After release, log viewed-versus-swiped, average duration, percentage viewed and where the curve drops, against our own similar-length videos.

## 3. Roblox Studio

- **Lighting is scriptable by the reference.** `LightingStyle` and `PrioritizeLightingQuality` are listed as read/write; `Technology` is deprecated. Another guide says to use Properties only. Change: preflight reads and logs both; test setting them once. VERIFIED that the docs disagree https://create.roblox.com/docs/reference/engine/classes/Lighting.md and https://create.roblox.com/docs/en-us/effects/light-sources.md
- **Realistic** gives the most advanced light and shadow; `ShadowSoftness` works only there. VERIFIED https://create.roblox.com/docs/en-us/environment/lighting.md
- **Too many lights may drop out** in Studio with Realistic; forum report, no official number. Change: few motivated lights per shot; compare a far light on and off. REPORTED https://devforum.roblox.com/t/studio-lighting-limitations/4078256
- **Range is not brightness.** Raising brightness does not extend a light's reach; SurfaceLight suits screens and panels. VERIFIED https://create.roblox.com/docs/en-us/effects/light-sources.md
- **Mesh detail falls with distance** (250 and 500 studs) on Automatic; Precise keeps it full. Change: Precise on hero and visible distant meshes. VERIFIED https://create.roblox.com/docs/en-us/parts/meshes.md and https://create.roblox.com/docs/reference/engine/classes/RenderSettings.md
- **Atmosphere has `StartDistance`.** Change: keep the subject clear and start haze behind them for depth. VERIFIED https://create.roblox.com/docs/en-us/environment/atmosphere.md
- **Post effects depend on quality level.** Change: keep the highest-level lock; keep blur in the edit, as now. VERIFIED https://create.roblox.com/docs/en-us/environment/post-processing-effects.md
- **Materials.** MaterialVariant is a tiling material for parts; SurfaceAppearance is fitted to one mesh, with normal, roughness, metalness and glow maps. Change: variants for walls and floors, SurfaceAppearance for hero props, tint for cheap variety. VERIFIED https://create.roblox.com/docs/en-us/parts/materials.md and https://create.roblox.com/docs/en-us/art/modeling/surface-appearance.md
- **R6 is safe.** R15 avatars move to new joints with no opt-out on 18 February 2027; R6 and saved Motor6D rigs do not change. Change: keep posing by `Motor6D.C0`. VERIFIED (Studio best-practice list) https://create.roblox.com/docs/reference/engine/classes/AnimationConstraint.md
- **IK.** Official examples use R15 limbs. An R6 arm is one block: it can aim, not bend. Change: get contact from arm aim plus moving the body, then measure hand-to-object distance. ASSUMPTION for R6; https://create.roblox.com/docs/en-us/animation/inverse-kinematics.md
- **Animation generation makes R15**, without props, faces or a second character, and external calls publish permanent assets. Change: not for our cast. VERIFIED (Studio skill `rbx-generate-animation`)
- **Mesh and texture generation** exist: meshes to 20,000 triangles, up to 8 named parts, image hint; 4K PBR texture option. Change: background props only, after a cost and permission check. VERIFIED from the tool descriptions; quality untested.
- **Capture.** `screen_capture` takes stills with a set camera; `video_capture` needs playtest; CaptureService is a player feature capped at 30 s. Change: keep the frame recorder. VERIFIED https://create.roblox.com/docs/reference/engine/classes/CaptureService.md
- **Official MCP server** is built into Studio and already connected; the toolset here includes everything the page lists and more. It can edit any place that is open, and not every edit can be undone. Change: save first and confirm the place name. VERIFIED https://create.roblox.com/docs/en-us/studio/mcp.md
- **Official Agent Plugin** (MIT) is settings for that same server plus a setup skill. Change: do not install; it duplicates what we have. VERIFIED https://github.com/Roblox/roblox-studio-agent-plugin
- **BloxLab** appears to be a real paid AI generator with a Studio bridge plugin. Its site returned error 503, so terms, operator and plugin permissions are unread; no independent review was found. It overlaps with the official generators and Blender. Change: do not adopt. Safety unknown, not proven bad. REPORTED https://bloxlab.io

## 4. Blender for Roblox

- **Mesh limits.** 20,000 triangles per mesh, one material per mesh, closed surfaces with thickness. Change: check in the export script; split hero props by material. VERIFIED https://create.roblox.com/docs/en-us/art/modeling/specifications.md
- **Textures.** One UV set inside 0-1; overlaps allowed. The page mentions 4096 px in one part and a 1024 maximum in another. Change: default 1024, test one larger map before relying on it. VERIFIED that the page conflicts https://create.roblox.com/docs/en-us/art/modeling/texture-specifications.md
- **Clean maps.** Base colour without baked light; OpenGL normals. VERIFIED https://create.roblox.com/docs/en-us/art/modeling/surface-appearance.md
- **Trim sheets.** Roblox recommends one shared strip texture across many objects. Change: one sheet per set for edges, frames and panels. VERIFIED https://create.roblox.com/docs/en-us/art/blender.md
- **Export.** FBX with embedded textures, FBX unit scale, no leaf bones, no baked animation for props. VERIFIED https://create.roblox.com/docs/en-us/art/modeling/export-requirements.md
- **Import drifts.** Roblox's import skill prefers GLB and warns of wrong scale, rotation and colour. Change: record size, triangles and facing before export, then compare in Studio. VERIFIED (Studio skill `rbx-import-asset`)
- **Accessories.** One mesh, up to 4,000 triangles, one attachment; the Accessory Fitting Tool adds it. An item that must follow the arm uses the shoulder attachment, not the collar. Change: check accessories in the most extreme pose. VERIFIED https://create.roblox.com/docs/en-us/avatar/rigid-accessories/specifications.md

## 5. Claude

- **Where skills load.** Project skills must be in `.claude/skills/<name>/SKILL.md`; a root `skills/` folder is not searched. Change: move live skills there; archive retired ones outside it. VERIFIED https://code.claude.com/docs/en/skills
- **Same-name skills.** Personal beats project. Change: the retired personal video skill must be disabled or renamed, or it can win. VERIFIED (same page)
- **Size.** SKILL.md under 500 lines; listing text cut at 1,536 characters; after compaction only the first 5,000 tokens of a skill return. Change: hard rules first. VERIFIED (same page)
- **Shape.** Description in third person with what and when; references one link deep; exact scripts for fragile steps, judgement for creative ones; test on three real tasks with a fresh session. VERIFIED https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices
- **CLAUDE.md** under 200 lines; conflicting rules are followed arbitrarily; `.claude/rules/` with paths load only when needed. Change: one map file, one home per rule. VERIFIED https://code.claude.com/docs/en/memory
- **Hooks enforce; text only advises.** PreToolUse blocks on exit 2 or a deny. A crash or timeout does not block unless `onFailure` is `block`. Change: set that on the few hard gates (recording, sending, spending) and test each with a failing case. VERIFIED https://code.claude.com/docs/en/hooks
- **Subagents** start without the conversation, and each costs usage. Change: one fresh, read-only reviewer at milestones with a bounded question; not for shared creative work. VERIFIED https://code.claude.com/docs/en/sub-agents and https://code.claude.com/docs/en/best-practices
- **Context.** Clear between tasks; after two failed corrections, restart with a better prompt; disable unused servers. VERIFIED (best-practices page above)
- **Seeing frames.** A 1080x1920 frame is read at full size (about 2,700 tokens); large contact sheets are shrunk; positions and counts are approximate. Change: judge faces and contact from full frames in labelled pairs, motion from ordered stills, and measurements from scripts. VERIFIED https://platform.claude.com/docs/en/build-with-claude/vision

## 6. Open-source tools

Licence and last push were read on GitHub (VERIFIED); usefulness is our judgement (ASSUMPTION). None was run. All are free.

| Tool | Licence, last push | Useful and compatible? | Risk and upkeep | Already have it? | Verdict |
|---|---|---|---|---|---|
| Cautioned/Blender-Animations-Plugin | GPL-3.0, Nov 2026 | R6 animation between Blender and Studio; could improve acting | Third-party plugin in two apps | Partly: code poses, converted clips | Test later, only if code poses fail |
| dillydog580/animate-roblox-characters | MIT, Jul 2026 | Pose and contact review steps fit R6 | Needs a Blender server that runs any code; fetches a rig with no stated redistribution licence | Partly: roblox-animation skill | Read for ideas |
| Roblox/roblox-blender-plugin | MIT, Apr 2026 | Upload from Blender | Account link, permanent uploads | Yes, import path | Skip |
| ahujasid/mcp-for-blender | GPL-3.0, Dec 2026 | Live Blender control | Runs any code; telemetry | Yes, headless scripts | Skip |
| EL4CTEO/blender-skills | MIT, Dec 2026 | UV and bake notes | Low if only read | Partly | Read if stuck |
| laSenu/roblox-in-this-town | MIT file, though GitHub does not classify it | Set building | Low | Yes, absorbed | Keep notes only |
| zriptic/roclicks-skills | MIT, Oct 2026 | Mesh work | Low | Yes, in use | Keep |
| adnvli/roblox-cinematic-animation | AGPL-3.0 | Camera ideas | Copied code would bind our public repo | Partly | Ideas only |
| PySceneDetect | BSD-3 | Finds cuts in references | Small dependency | Yes, own scripts | Skip unless ours miscounts |

## Recommended capabilities

| Capability | Why |
|---|---|
| Timed story reel with the real voice | Finds story and pace faults while cheap |
| Pose check: silhouette, thought, contact, offset | Direct fix for stiff acting |
| Colour strip plus greyscale check | Subject reads on a phone |
| Studio preflight: lighting style, quality, mesh fidelity, place name | Removes hidden drift |
| Import check: size, triangles, facing, colour | Stops bad props early |
| Full-frame labelled pairs and ordered stills | Claude sees what viewers see |
| Few blocking hooks that fail closed | Real enforcement |
| Sound licence log | Avoids worldwide blocks |
| Post-release log | Learning from real viewers |

## Unnecessary tools

| Tool | Reason |
|---|---|
| Official Agent Plugin | Same server already connected |
| BloxLab | Unverified, overlapping, account needed |
| Third-party Studio or live Blender servers | Duplicate access, more risk |
| Studio animation generator | R15 only, permanent assets |
| Rojo and game frameworks | We make films, not games |
| More always-on subagents | Cost without shared context |

## Verified limits

| Limit | Value |
|---|---|
| Triangles per mesh / rigid accessory | 20,000 / 4,000 |
| Automatic mesh detail drops | 250 and 500 studs |
| CaptureService video | 30 s |
| Shorts length | 3 minutes |
| Active claim over 1 minute | Blocked worldwide |
| SKILL.md / CLAUDE.md guidance | 500 / 200 lines |
| Skill description field | 1,024 characters |
| Hook text added to context | 10,000 characters |

## Open assumptions

| Assumption | Cheapest test |
|---|---|
| R6 contact works by aim plus body offset | One pick-up shot, distance measured |
| Lighting properties can be set by script | Set and read back in a scratch place |
| Ad safe box suits normal Shorts | Overlay on a phone screenshot of the app |
| Textures above 1024 survive in Studio | One prop at 1024 and 2048, same camera |
| Few lights avoid dropouts | Same frame with far lights on and off |
| Better staging raises retention | Compare the next releases with our own history |
