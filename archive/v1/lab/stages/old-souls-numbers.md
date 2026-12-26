# Old Souls in numbers

The targets every check measures. Old Souls = `reference videos/old-souls.mp4` (notes: `lab/old-souls-study.md`).
Take his techniques only, never his story, characters or sets.

## Which copy to measure
- **Picture** targets come from his three 1080p videos (`reference videos/os-ghost/hexed/skins-1080.mp4`).
- `old-souls.mp4` is 360p: its compression softens detail, kills grain and invents little lights. Use it (and
  os-stitched-360) for pacing, camera and shot mix, and by eye only.

## Frame
- Every video is 1080x1920, vertical (9:16), 30 fps (zaiyh confirmed 2026-12-14).

## Picture (`scripts/roblox/look_check.py <frames dir>`)
- Sharpness, brightness: within 15% of his. Detail: 0.85x-1.62x (1.62x = his upper quartile; zaiyh 2026-12-16 kept the detailed hall over a 1.15x cap).
- Black share: within 3 points.
- Blown whites (min RGB >= 235): median <= 1%, no frame over 8%. White hair, shirts and arms keep their shading.
- No black rooms, no milky frames, no halos.

## Shot mix (of all shots, measured on the REAL camera with shot_mix, not the paper)
| Size | Share |
|---|---|
| Wide / establishing | ~25% |
| Full figure in the set | ~30% |
| Waist-up (dialogue) | ~20% |
| Prop insert (<= 1 s each) | ~15% |
| True close-up, peaks only | ~10% |

Blocky heads read as close-ups below ~6 body-studs of frame height.

## Camera and cutting (measured on his 139 shots)
- ~90% of shots move: 66% push in (median ~17%/s, ~19% closer per shot), 14% pull out, 11% static.
- ~5 deg roll drift on 20% of shots. Pans small. Real 3D moves with parallax, never a zoom in the edit.
- Median shot 1.07 s (half of them 0.75-1.57 s). Cut on words. Our gate: median <= 1.3 s, none over 3 s.
- Motion inside shots: aim for 100% of his; under 70% fails (video_check).

## Voice, captions, sound
- Voice ~205 wpm overall, the reveal slower (~163 wpm), median pause ~0.3 s.
- Length: his video is 2:52. Ours: set per video by zaiyh's target (words = minutes x 205), never over ~600 words.
- Captions: one white word, hard switch on the word's first frame, same spot, never blank, no pop/fade/slide
  (captionStyle 'oldsouls', `src/remotion/Captions.tsx` CAPTION_OLD_SOULS). Other text lives IN the world.
- Sound: voice on top; music clearly audible on a PHONE speaker (check through a 350 Hz high-pass); stereo; effects fit.
