# The Well v1: what not to do

zaiyh scrapped it, 2026-12-13: "extremely laggy and buggy ... textures glitching ... camera angles nothing like Old
Souls ... 3:48 extremely long ... no mistakes, that's what we said". Every row was measured on its frames; every fix is a
gate in the stage files. Post-mortem: `lab/lessons.md`. The reviewer checks every row.

| # | What went wrong | The fix (a gate, not a hope) |
|---|---|---|
| 1 | Camera went through walls, trees, shelves, the well lid, actors mid-move: 41 pops, 36 shots. Only the 55% frame was ever checked. | overlap_check scans the LENS on every 3rd frame of every shot: lens inside a part, a part within 2.2 studs ahead. Zero LENS lines or the shot is re-pathed. |
| 2 | 10% frozen frames, freezes up to 1.3 s (OS 2%): the live recorder (studio_vrec) dropped poses. | Final frames come from studio_rec.py (frame by frame). studio_vrec only for drafts. video_check: frozen <= 2%. |
| 3 | Textures smeared and crawled every frame: compressed live video + bilateral smoothing. | Judge any look filter on a PLAYED clip of 60+ frames, never on stills. |
| 4 | Nobody moved: 80 of 123 shots near-static, people facing the lens arms out (A-pose). Motion 31% of Old Souls. | Every shot has an action. No idle A-pose ever. Background people move too. video_check: motion >= 70% of Old Souls. |
| 5 | Camera nothing like Old Souls: slow, eye level, waist-up, centred, the close()/facing() helpers everywhere. | Shot plan built from the grammar before any code; our frames placed next to his at the same beat. Helpers are tools, not a style. |
| 6 | Shots 1.8 s median, up to 3.8 s (OS ~0.8 s); 32 cuts/min vs 78. | Cut on words: a line of 2+ s is 2-3 angles or a jump-cut push. Median <= 1.3 s, none over 3 s. |
| 7 | 3:48 long (OS 2:52): 772-word script. | Script <= ~600 words; running time stated before approval. Target length set per video. |
| 8 | Shots with nobody in them for 2-4 s: empty room, pipes, a note macro, jars, a facade. | No-face shots max 1 s, only as inserts that name the line. |
| 9 | The same setup over and over: Gran facing the lens ~20 times; the same head-from-below for 7 s; 12 shaft POVs. | No setup more than 2 shots in a row; each set gets wide, full, low 3/4, over-shoulder, insert. |
| 10 | Shaft and rim POVs: tunnels of blown-white rings, half the frame stone, tiny figures. | Max 2 POVs per video. No surface within 3 studs of a light. A POV frames a FACE. |
| 11 | Giant faces cut at the frame (from below, cut at the eyes), big hats cropped. | Close-ups only on the 3-5 peak lines, eyes-to-chin, head whole. |
| 12 | Legs splayed while walking, people overlapping, the lantern a floating black block. | Mixamo walk on flat ground, checked PLAYED. Held props attached to the hand and visible as the object. |
| 13 | Full recording drifted 1.4 s out of step; found only after it was sent. | Final frames ARE studio_rec frames; sync proven per shot. |
| 14 | Sent without anyone watching it start to end. | zaiyh checks every video (V1, V2, V3). Before each: video_check + 1-fps sheets read by me. |
| 15 | 7 review rounds on stills, then the faults that mattered were never reviewed. | The reviewer checks paper and stills with the whole rulebook as its brief; zaiyh checks everything that moves. |
