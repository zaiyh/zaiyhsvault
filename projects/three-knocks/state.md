# Three Knocks: state

**Rough cut: APPROVED (2026-12-31, 14:26):** "Yep, continue, go." It locks order, angles, sizes and places. Told with it: s13 s48 s30 get fixed; the brother is Eli.
**Now (2026-12-31, 23:10): STOP 3, FIRST CLIP, sent to zaiyh; waiting for the yes (`v1_yes` empty).** s1-s10, 12.9 s, voice, captions, own knock sounds, no song. All checks pass on it. Files: `renders/three-knocks/Three Knocks V1 *`. Studio is process 9520, started by the main chat 22:16.
**Next:** after the yes: hard samples (s60, s43-s46, s34), then the acting of s11-s71 in the same way, scene by scene.
**How the clip is made:** record with `sync.py scripts/roblox/record.py ... --from A --to B` (`REC_POLISH=0`; a calm shot such as s2 fails the speed check alone, record it with its neighbours), `studio/make_clip.py <rec> [<re-recorded>:<first frame>]` (softens .7 px, or look_check fails on sharpness), `make_captions.py <frames>` (`raised` = word at the top where the usual spot is on a face), `make_sounds.py`, `scripts/mix_audio.py`, Remotion `BlenderFinal`, sound put on with libfdk_aac.
**Moon Animator:** works here (tested 2026-12-31 with `moon_status` on our place): Moon Animator 2 plus moon-animator-mcp 0.1.4 in `out/tools/`, helper `lab/anim-tools-test/moon.py`. For the big acting moments from the first clip on.
**Approved (quoted, dated):** story: "That script is approved" (2026-12-31) | look: | finished:
**Locked by it:** every word of `script.txt`, the title Family Always Knocks Three Times, the crown as story prop.
**Hard shots, make first:** the two Junes passing in the doorway (s60); the table test (s43 to s46); the wet crown through the mail slot (s34).
**Look out for:** the copy leaves easily, so the picture carries the fear (s57); s15 to s22 is backstory and must move; real June has mud and no crown until the end, the copy is spotless; a solid front door with no window beside it.
**Passed hard samples:** none
**Open faults:** s25 shoe soles fill the lower third; s41 dark; s70 he is only a black shape; s30, s46 and s57 darker than Old Souls; s60 both Junes about 20% of the height; s62 hand very bright; not run again after the last shoe change: s11-s14, s28-s29, s39 and s68 passed, s35-s38, s43-s46, s49-s67, s71 open; middle shot 1.38 s, aim 1.3; s60 3.06 s; check 8 to 10 shots at a time (memory)
**Notes from zaiyh that apply to every scene:** `zaiyh.md`
**Unchecked:** nobody has heard the voice or the new knocks; the clip was judged from frames, not played; camera moves of s13 s14 s15 s17 s20 s22 s51 s61 must be judged by eye; the last script changes had no new reader
**Hours used / budget:** about 2.5 (most of it moving this computer to the newest version) / about 5 h
