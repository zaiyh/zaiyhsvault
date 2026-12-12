# Name Bell v1 (out/Name Bell v1.mp4, 2026-12-12) vs Old Souls

Both videos watched: 20 frames at matching points through each (out/ref/cmp/sheet0-1.jpg, Old Souls top row), and
every shot measured with scripts/cam_study.py (out/ref/os_cam.json, out/ref/nb_cam.json).

| | Old Souls | Name Bell v1 |
|---|---|---|
| length | 171.9 s | 159.0 s |
| shots (detected) | 139 | 102 (111 written; soft cuts merge) |
| shot length mean / median | 1.23 / 1.07 s | 1.56 / 1.40 s |
| shots that move | 123 of 139 | 96 of 102 |
| push-pull % (median / p75 / p90) | 12.5 / 27 / 40 | 12.2 / 20 / 30 |
| pan, frame widths | 0.09 / 0.15 / 0.29 | 0.09 / 0.17 / 0.24 |
| camera speed | 4.9 / 7.3 / 12.2 | 4.1 / 6.8 / 9.8 |
| roll, degrees | 0.7 / 1.6 / 5.1 | 1.75 / 3.6 / 5.5 |
| voice pitch / syllable rate | 184.7 Hz / 6.03 per s | 180.5 Hz / 6.08 per s |

The camera now moves like Old Souls'. The voice matches too. The gap is in what the camera looks at:

1. **Too many big-head close-ups.** From the belfry on (E to G), most shots are a face filling the frame, often from
   under the chin, with the top of the head cut off. Old Souls almost never fills the frame with a face: its shots are
   waist-up or full-body, with the person about a third to half of the frame and their hands doing something (holding a
   watch, a sign, a box).
2. **Dark, empty second half.** The belfry at night is a black or navy background behind the faces. Old Souls stays
   bright and warm even indoors at night: lamps, screens and coloured light, and something to see behind every head.
3. **Sparse sets behind the action.** Old Souls packs every shot with readable story props (monitors, posters, signs
   with writing, the console). Our square is good, but the belfry and home read as plain walls and wood.
4. **Cuts 25% slower** (median 1.40 s against 1.07 s). Old Souls cuts about once a second.
5. **Too much roll and shake.** Ours tilts about twice as much (median 1.75 deg against 0.7 deg), and the motion blur
   smears the fast moves (the "Keeper" frame at about 138 s is a smear).
6. **Fewer two-shots.** Old Souls often has two characters reacting in one frame (parents with the babies, the
   commander and the boy). Ours goes face, cut, face.

## Fixes for v2 (by impact)
- Re-frame the close-ups (E-G) as medium shots: chest-up at the closest, the person off-centre, hands and the prop in
  frame, at eye level or slightly above (no under-chin).
- Light the belfry like a lamp-lit room: warm lanterns on the piers, bright enough that the walls and bell show, so no
  black backgrounds.
- Dress the belfry and home: bedrolls, blankets, kids' drawings, a lantern on every pier, the list pinned up.
- Split shots longer than 1.5 s into two angles of the same moment.
- Halve the handheld roll; motion blur strength about 0.5.
</content>
</invoke>
<invoke name="PowerShell">
<parameter name="command">git add lab/reports/name-bell-vs-old-souls.md; git commit -q -m "name-bell v1 vs Old Souls: measured comparison and v2 fixes`n`nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"; git push -q; git log --oneline -1