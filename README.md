# zaiyh's vault: blocky story studio

Private backup of the blocky story studio: a code-only pipeline (Blender with Roblox R6 characters as the main engine, Remotion for captions and sound, the older Three.js engine as a fallback, with Python helper scripts) that renders narrated blocky-avatar story shorts.

## Layout
- `src/` engine: avatars (outfits, hair, faces, gear, jewelry, crowds), sets, looks/lighting, VFX, camera, post.
- `scripts/` build, storyboard, audio alignment and mix, QA score, spacing check.
- `projects/<video>/` each video's script, cast, beats, `make_story.py` and story; `refs/` holds cast sheets, storyboards and test stills.
- `lab/` review rules (`lessons.md`), `pacing.md`, `cine-kit.md`, score reports.
- `sfx/` sound effect library (see `sfx/credits.json`).
- `skills/` copies of the Claude skills the studio is made with (backed up here).
- `docs/animations.md` every body animation clip, with what changed and when.
- `docs/history/` notes, patches and preview sheets from the engine-pieces and studio-upgrade rounds.

## Not stored here
`node_modules/`, `out/` renders, final MP4s, narration and voice WAV/MP3 files, and generated `final.json` / `storyboard.json` (see `.gitignore`). Run `npm ci` to restore dependencies.
