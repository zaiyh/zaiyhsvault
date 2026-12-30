# Three Words: notes

## Voice take 1 (2026-12-29)
- Adam - Dominant, Firm (pNInz6obpgDQGcFmaJgB), eleven_v4, 1 take, an acting tag on every line, 711 credits. Flow RcfhfHIYV5G2tsfT4whQ. Raw 60.8 s, 174 of 174 words.
- `VOICE_PITCH_ST=3.5 slow_section.py raw.wav words_v1.json narration.wav words.json 107 173 1.2 0.35 1.03 0.5` (slow part = "He spent all his words on you" to the end), then trimmed at 51.33 s.
- The acting measured on the raw read: whispers about 105 Hz and -30 dB, birthday shout 283 Hz, "Alfie, lie flat!" 327 Hz and -13 dB, the peak of the file.
- The "t" of "flat" ends at 51.30, after a short closure. align.py put the end at 51.02, which would have chopped it. Whisper can hear that "t" as an extra word; it is not one.
- Voice files and mixes stay out of git.

## 2026-12-29 Kitchen and cast, made Pie's way
- Cast: `studio/outfits.txt` (Dad green jacket and beard, Mum yellow snowflake jumper and low bun, Alfie grey hoodie and red scarf), dressed by `studio/tryon.py`. Hair that hid the eyes was thrown out.
- Kitchen: `studio/kitchen_ref.luau` on `studio/setkit.luau`, number on a real arm in `studio/wrist.luau`, shot with `studio/frame.py`. Store ids: table 335623488, chair 4141528973, lamp 101485580238499, cake 5002633399, stove 18565933034, shelf 130330677724044, clock 13044963069. Cupboards built by hand (teal store set 139151912395047 arrives empty).
- A table 3.4 high hides Alfie (he is 4 tall): table 2.86, chairs .85.
- Lenses that work (from `find_angle.py`, then looked at): low corner past the chair `4.69,3.56,2.18>-1.04,4.29,-3.36@62r-5.8`; cake in front `1.72,5.58,4.62>-0.17,3.86,-2.96@63r6.9`.
- Dad's burnt yellow face came from the number's own light, not the lamp: `light = .1` when the wrist is beside a face. Kitchen passed my own look (kit8); zaiyh has not seen it.

## 2026-12-29 Lake
- `studio/lake_ref.luau`. Dusk, not flat white day as the look page said: the kitchen window shows dusk seconds before, so a white noon would not match. Warm cabin far behind, cold blue ice in front.
- Store ids: frosted pine 11590212184, snowbank with trees 13921533984, jetty 11138299907, boat 90949107656776, cabin 98246423465513 (scale .1).
- `KEEP=1 frame.py ...` photographs without rebuilding. 670 crack parts made a build pass two minutes; branch chance .3, one level, builds in seconds.
- Dad lying: arm at 214, so the inside of the wrist faces a low lens. Faces: "terror" is comic, "roar" is angry; "scared" and "shock" fit.
- To fix: a bigger shout for Dad, better ice slabs.

## 2026-12-29 Street and hospital
- `studio/street_ref.luau`: store ids house 1486589794, house with turret 8915687805, shop 304883308, lamp 11324928349, clock 841866949, stall 314331436, pram 17406034041, snowman 11901972106. Sloping faces of a store house are found by their angle and turned to snow.
- The built-in dusk sky renders green here. Painted gradient walls (SurfaceGui, LightInfluence 0) give the blue-to-mauve dusk; do the same behind the lake.
- Neon orange turns lemon at this exposure. Windows want about 186,84,26, a lampshade 170,100,52.
- `studio/hospital_ref.luau`: bed 5138086032, monitor 5542454341, books 7719165640, armchair 15949595371. The quilt is an EditableMesh built in the set file, vertices relative to a fixed point; the part's CFrame is that point, not the middle of the box.
- Material Fabric reads as rough metal on hand-made parts. SmoothPlastic instead.
- Seven outfits added for townspeople (outfits.txt). Photos take 2-9 s each when Pie's Studio is also working: three angles a run.
