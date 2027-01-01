# Sound library: what each sound is for

Read this before placing sounds. The first table is the user's own pack with the user's own instructions; follow them.
The second table is the public-domain set fetched for the story world (rain, fire, crowds). Use both: the pack gives the
edit its punctuation (pops, whooshes), the second gives the world its sound.

## The user's pack (their labels)
| Sound | Length | What it is | Where to use it |
|---|---|---|---|
| `whoosh_air` | 0.97 s | whoosh (the click at the end removed) | camera whips and fast moves |
| `bell_pop` | 0.86 s | pop in / pop out with a bell-like ring | NOT USED (zaiyh 2026-12-10) |
| `loading_soft` | 1.03 s | soft loading sound | when something is loading, filling or getting ready |
| `pop_soft_in` | 0.17 s | soft pop-in | a gentle appearance; a good default pop |
| `camera_shutter` | 0.64 s | camera shutter | a snapshot, a freeze, a reveal held like a photo |
| `riser` | 1.84 s | riser | NOT USED (zaiyh 2026-12-10) |
| `riser_fear` | 7.15 s | fear riser (long) | NOT USED (zaiyh 2026-12-10) |
| `whoosh_quick` | 0.23 s | soft quick whoosh | small fast moves: a gesture, a quick pan, an object passing |
| `clock_tick` | 2.98 s | ticking clock | time passing, waiting, a countdown |
| `pop_soft` | 0.12 s | soft pop | small appearances and face changes |
| `loading_anim` | 3.81 s | soft loading for animation | under something being built, drawn or assembled on screen |
| `money` | 0.83 s | money sound | money, prices, treasure, a reward |
| `till_beep` | 0.11 s | short scanner beep of a shop till | a thing passes the reader at a till |
| `pop_b` | 0.76 s | pop | appearances; alternate with the other pops |
| `click` | 0.19 s | click | a switch, a decision, a small precise action |
| `whoosh_short` | 0.15 s | whoosh | camera whips and fast cuts; alternate with whoosh_air |
| `riser_burst` | 2.31 s | soft riser that starts slow and then bursts | NOT USED (zaiyh 2026-12-10) |
| `pop_c` | 0.23 s | pop | appearances; alternate with the other pops |
| `transition` | 0.77 s | transition sound | NOT USED (zaiyh 2026-12-10) |
| `build_place` | 0.38 s | wooden thunk with a clack as the piece locks (a build being placed) | on the frame any build (wall, ramp, floor) appears; keep it quiet: gain -8 so it sits well under the voice |
| `snore` | 1.1 s | a funny snore | zaiyh: the kid asleep at his computer at the very start; a quick one |
| `yay` | 3.98 s | the "Yayyy" sound effect | zaiyh: the moment the hero wins and starts celebrating (final-circle: the fireworks) |
| `coconut_fall` | 0.42 s | a hollow thud like a coconut falling (zaiyh, goofy meme sounds pack, 2026-12-06) | something thrown or dropped landing, for a comic beat; Final Circle: right after the skeleton throws his weapon away |
| `funny_fart` | 0.22 s | a short funny fart (zaiyh, goofy meme sounds pack, 2026-12-06) | comic beats: a fail, an awkward pause, an embarrassing moment. Low one-shot: use gain about +8 with duck 6 to be heard on phones |
| `even_funnier_fart` | 0.63 s | a longer, even funnier fart (zaiyh, goofy meme sounds pack, 2026-12-06) | the biggest comic fail or punchline. Use gain about +8 with duck 6 to be heard on phones |

How to place them:
- **Pops and clicks** go on the frame something appears, changes or is pointed at. Vary them: do not use the same pop twice in a row.
- **Whooshes** go on camera whips and fast moves, starting on the first frame of the move.
- **Never use `riser`, `riser_fear`, `riser_burst`, `warrior_risers`, `transition`, `bell_pop`, `magic_shimmer` or `pop_b`**: no risers, no transition sound and no dings (`bell_pop`, `magic_shimmer`, `pop_b`: zaiyh 2026-12-11 heard it as a ding) (zaiyh, 2026-12-10: "I will not be using those no more"). The files stay in the library but are not placed.
- **`clock_tick`, `loading_soft`, `loading_anim`** run under waiting, counting or building moments; keep them a few dB down (`gain` -4).
- Keep the rain, fire and crowd layers as they are; these sounds are added on top, never instead.

## The story-world set
| Sound | Length | Kind | Source title |
|---|---|---|---|
| `pop` | 0.5 s | single event | cartoon poppyup appearances -0003.aiff |
| `drip` | 0.47 s | single event | Water_drop_9.wav |
| `thunder` | 4.0 s | single event | Thunder Clap |
| `splash` | 2.0 s | single event | Water splash, emptying a bucket 1 |
| `rain_light` | 30.0 s | background layer (give it `dur`) | Light rain falling at night in Hawaii |
| `rain_heavy` | 30.0 s | background layer (give it `dur`) | Heavy rain_clear recording |
| `fire` | 30.0 s | background layer (give it `dur`) | fire crackles |
| `crowd_panic` | 11.73 s | background layer (give it `dur`) | Crowd Screaming |
| `crowd_cheer` | 5.13 s | background layer (give it `dur`) | Short Crowd Cheer 2.flac |
| `hiss` | 3.0 s | single event | Steam.wav |
| `bike_bell` | 1.2 s | single event | bicycle-bell_04.wav |
| `car_horn` | 1.2 s | single event | Car_horn_mid.wav |
| `city_traffic` | 30.0 s | single event | busy city 05 |
| `waves` | 30.0 s | single event | waves_1.wav |
| `forest_birds` | 30.0 s | single event | sfx_amb_forest_spring_afternoon-01.wav |
| `kids_laugh` | 4.0 s | single event | Giggling.wav |
| `thud_pile` | 0.58 s | single event | Heavy Metal Thud on Ground |
| `car_pass` | 2.5 s | single event | Fast Car Passing by |
| `engine_idle` | 20.0 s | single event | 120621 Car engine idle variations, 'turn it off', Blyth.wav |
| `night_market` | 30.0 s | single event | Walking through the noisy food commercial street |
| `crunch` | 1.2 s | single event | Crushed Can.wav |
| `warrior_risers` |  s | single event | NOT USED (zaiyh 2026-12-10) |
| `alarm_ring` | 2.5 s | single event | uncle.mp3 |
| `horse_whinny` | 1.87 s | single event | Horse |
| `horse_gallop` | 15.85 s | background layer (give it `dur`) | G38-02-Horse gallops In Out.wav |
| `desert_wind` | 13.32 s | background layer (give it `dur`) | desertwind1FINAL.wav |
| `ricochet` | 1.2 s | single event | Whizzby |
| `sea_waves` | 17.99 s | background layer (give it `dur`) | Harbor Ambience 2 |
| `ship_creak` | 14.74 s | background layer (give it `dur`) | Creaking Wooden Floor |
| `seagulls` | 11.42 s | background layer (give it `dur`) | Seagulls |
| `cannon_fire` | 1.47 s | single event | Cannon1.wav |
| `water_splash` | 2.0 s | single event | WATRSpls_Big Ice Piece Drop On Water In The Woods_Jaku5.wav |
| `sail_flap` | 2.0 s | single event | RAH_Flapping_Fabric_1.flac |
| `balloon_inflate` | 1.4 s | single event | Balloon-Inflate-01.wav |
| `sea_rush` | 30.0 s | background layer (give it `dur`) | back of ferry boat.wav |
| `wheel_spin` | 1.5 s | single event | Ratchet Wrench Avg Speed Multiple |
| `vomit` | 0.58 s | single event | Gagging / Vomit / Throwing up |
| `telescope_clang` | 1.0 s | single event | ANI Big Pipe Hit |
| `sneeze_big` | 1.5 s | single event (peak at 0.16 s: lead 0.16) | Man Sneezing Sneeze |
| `sneeze_small` | 1.0 s | single event | Man Sneezing Sneeze 2 |
| `sneeze_tiny` | 0.69 s | single event (sneeze_small pitched up x1.45, -3 dB; a kid's tiny achoo) | made from sneeze_small |
| `wind_gust` | 2.5 s | single event (swells to its peak at 1.37 s) | Strong Wind Sound Scape |
| `hail` | 23.6 s | background layer (give it `dur`) | Rain and hail fall on ground - Close Up |
| `brass_band` | 5.7 s | background layer (give it `dur`) | army-band-1 |
| `metal_clatter` | 1.2 s | single event (peak at 0.63 s) | Metal Clatter 2.wav |
| `hose_spray` | | single event | garden hose spray |
| `air_horn` | 0.7 s | single event (handheld canister horn) | Bicycle air horn 001 (3).wav |
| `dog_bark` | 1.0 s | single event | Small dog bark |
| `splat` | 0.6 s | single event (tomato hit) | splat2.ogg |
| `plastic_snap` | 0.6 s | single event (something plastic breaking) | Snap.wav |
| `slide_whistle` | 0.6 s | single event (comic wobble or near-fall) | classic dizzy take slide whistle.wav |
| `yawn` | 2.0 s | single event | single yawn |
| `sword_shing` | 1.2 s | single event | Sword Unsheath |
| `shovel_dig` | 0.7 s | single event | Shovel.wav |
| `lantern_creak` | 1.0 s | single event (small metal creak) | Gate Creak 4 (tiny).mp3 |
| `squeak_toy` | 0.6 s | single event (Flossie's signature chirp in gnomes) | Squeaky Dog Toy |
| `tiny_feet` | 23.9 s | background layer (give it `dur`): many people running | R26-12-Many People Run then Walk on Hard Surface |
| `wind_soft` | 30.0 s | background layer (give it `dur`): faint breeze, good under silences | a gentle breeze, wind 6 |
| `goo_squelch` | 0.8 s | single event (slime squelch; liars-blue's goo) | Slime 27.wav |
| `pan_sizzle` | 3.0 s | single event (frying sizzle) | BACON FRYING SIZZLE POP.wav |
| `crowd_gasp` | 1.0 s | single event (one person's gasp; layer two for a crowd) | Gasp 4.wav |
| `radio_tune` | 2.5 s | single event (AM radio dial tuning) | AM Tuning.wav |

| `step_1` .. `step_6` | 0.27 s each | single events: one footstep each, cut from `footsteps_hall` by `scripts/sfx_steps.py` (hit about 0.02 s in). Cycle them for a walk or a run, one per footfall on screen | made from footsteps_hall |

**Part of a recording** (2026-12-25, Streetlight): a one-shot in sounds.json may carry `"from"` (seconds into the file),
`"len"` (seconds) and `"fade"` (fade-out seconds, default 0.025): one creak out of `ship_creak`, a laugh cut on the scene change.
`mix_audio.py --stems <prefix>` also writes the voice, music and effects as mixed, and `scripts/phone_mix_check.py` measures
them through a 350 Hz high-pass (music must sit 8 to 14 dB under the voice there). Nothing under about 350 Hz plays on a phone:
`heartbeat`, `thud_pile`, `coconut_fall`, `whoosh_quick` and `lantern_creak` are almost all below it.

**Music level (`bed`)**: a shot's `sfx` item `{"type": "bed", "level": dB, "fade": s, "at"|"word": ...}` sets the music
level from that frame on (-99 = off). Gnomes uses it to cut the music on "Crack!" and fade it back on "Grandma was right".
| `magic_shimmer` | 1.5 s | single event | NOT USED (zaiyh 2026-12-10) |
| `cloth_rip` | 0.8 s | single event | Short Ripping Sound, Kodack. A shirt bursting (the berry puff) |
| `coat_zip` | 0.3 s | single event | Made in code, 2026-12-27. A coat zip pulled in one go (Class Photo) |
| `button_ping` | 0.5 s | single event | Coin dropped on table 3, HoseNoseSounds. Buttons popping off and landing |
| `room_tone` | 26.0 s | background layer (give it `dur`) | Quiet Neighborhood Ambience (light wind), ahriik. Outdoors only: it is a street, not a room |
| `school_hall` | 30.0 s | background layer (give it `dur`) | AMB COLEGIO Y PAJAROS, nickmed401. School murmur with birds, far under (-20) |
| `cough` | 1.5 s | single event | Woman coughing three times, Ashe Kirk. royals: Mom coughing before the truth |
| `wings_flutter` | 1.4 s | single event | Bird Flap B 03. royals: the pigeons flying off the roof |
| `wood_collapse` | 3.0 s | single event | building collapse / demolition, greyfeather. royals: the bell tower falling (layer with thud_pile) |
| `electric_crackle` | 17.5 s | background layer (give it `dur`) | Crackle, AtevonHes. royals: Ren's aura and lightning. 12 hard clicks a second: for a lamp or an opening use `electric_soft` (zaiyh 2026-12-25) |
| `electric_soft` | 17.5 s | background layer (give it `dur`) | made from electric_crackle by `scripts/sfx_soft.py`: a soft, even fizz |
| `clock_soft` | 4.0 s | background layer (give it `dur`) | made from clock_tick (10 hard ticks a second) by `scripts/sfx_soft.py`: a muffled wall clock, 2 ticks a second |
| `hiss` as a fizz | | warning | climbs 15 dB over its first 0.7 s, which zaiyh heard as a riser (2026-12-25): only from 1.2 s on, where it falls |
| `boom_deep` | 3.0 s | single event | DistantBomb, stemsandseedspod. royals: each "Boom" as the city goes dark |
| `fire_whoosh` | 1.5 s | single event | ESE - WHOOSH - CALM - Fire Flame, EpicSoundEffects. royals: Aldric's gold fire |
| `heartbeat` | 0.9 s | single event | Single Heartbeat HQ, Lunardrive. royals: under "Never show them all of it" |
| `crystal_crack` | 1.2 s | single event | glass-shattering_01, C_Rogers. royals: the crystal cracking, Dad's ring splitting |
| `crowd_laugh` | 4.5 s | single event | Laugh Group of Children, FunWithSound. back-row: the class laughing at the letters (layer with group_laugh_mock) |
| `group_laugh_mock` | 2.5 s | single event | Crowd laugh.wav. back-row: the class laughing at him; Hana's laugh on top |
| `classroom_chatter` | 24.6 s | background layer (give it `dur`) | People talking (Adults & Children), Breviceps. back-row: full classroom murmur, far under (-18) |
| `paper_rip` | 2.0 s | single event | Paper Tear.wav, Marissrar. back-row: "Rip." Hana tearing the letter |
| `papers_throw` | 3.4 s | single event | Papers Tossed into Air; falling 1.wav, RossBell. back-row: homework ripped and thrown in the air like snow |
| `locker_slam` | 1.5 s | single event | Casillero.wav, JDax88. back-row: "Bang." Ryo slamming him into the lockers |
| `marker_write` | 2.73 s | single event | scribble.mp3, indigosierra. back-row: words written on his desk |
| `chalk_board` | 15.7 s | background layer (give it `dur`) | writing_charcoal_board.wav, rui_aires. back-row: the teacher writing on the board, ignoring it |
| `school_chime` | 5.0 s | single event | 4-tone chime WESTMINSTER, mpaol2023. back-row: the Japanese school chime (class start / after school) |
| `book_thud` | 0.37 s | single event | book hits floor.wav, buzbe20. back-row: "Thud." the notebook landing under the tree |
| `page_turn` | 0.7 s | single event | turnPage.mp3, partheeban. back-row: opening the notebook to the first page |
| `footsteps_hall` | 12.5 s | background layer (give it `dur`) | Japan_Matsudo_Hotel_Stairwell_Footsteps.wav, RutgerMuller. back-row: walking down to the schoolyard |
| `dark_drone` | 30.0 s | background layer (give it `dur`) | spacedrone3.wav, Elektrocell. back-row: the low hum under the notebook ending |
| `scream_woman` | 1.35 s | single event | made with ElevenLabs 2026-12-26, picked by measurement, not yet heard by zaiyh. one woman's terrified scream, about 1.2 s. raffle: Mrs. Pike wins |
| `kids_crying` | 12 s | background layer (give it `dur`) | made with ElevenLabs 2026-12-26, picked by measurement, not yet heard by zaiyh. two small children crying. raffle: the Pike kids |
| `slow_clap` | 6.3 s | background layer (give it `dur`) | made with ElevenLabs 2026-12-26, picked by measurement, not yet heard by zaiyh. slow, polite clapping from a small crowd, no cheering. raffle: the town claps the winners |
| `spoon_mug` | 0.8 s | single event | made with ElevenLabs 2026-12-26, picked by measurement, not yet heard by zaiyh. a teaspoon on an enamel mug, twice. raffle: Mum on the roof |
| `candles_blow` | 1.6 s | single event | made with ElevenLabs 2026-12-26, picked by measurement, not yet heard by zaiyh. a child's quick breath in (0 s), then one long breath out over candles (from 0.7 s). candles: the boy blows out forty-one |
| `family_sing` | 5.4 s | single event | made with ElevenLabs 2026-12-26, picked by measurement, not yet heard by zaiyh. a small family singing Happy Birthday, slow and unaccompanied; the words can be made out, keep it low. candles: the morning |
| `baby_giggle` | 1.1 s | single event | made with ElevenLabs 2026-12-26, picked by measurement, not yet heard by zaiyh. one baby giggling. candles: the baby in the baker's street |
| `party_blower` | 0.7 s | single event | made with ElevenLabs 2026-12-26, picked by measurement, not yet heard by zaiyh. one paper party blower, a short toot that droops. candles: the party |
| `duck_quack` | 0.41 s | single event | Freesound CC0, 2026-12-29, picked by title and measurement, not yet heard by zaiyh. two quacks. pie: the kicked duck |
| `gulp` | 0.44 s | single event | Freesound CC0, 2026-12-29, picked by title and measurement, not yet heard by zaiyh. a swallow. pie: the boy after the bite |
| `wipers` | 4.23 s | loop | Freesound CC0, 2026-12-29, picked by title and measurement, not yet heard by zaiyh. wipers from outside the car, steady |
| `tire_skid` | 1.4 s | single event | Freesound CC0, 2026-12-29, picked by title and measurement, not yet heard by zaiyh. tyre squeal, loudest at the start. pie: the swerve |
| `chair_scrape` | 1.0 s | single event | Freesound CC0, 2026-12-29, picked by title and measurement, not yet heard by zaiyh. wooden chair pushed over a hard floor |
| `whistle_man` | 2.37 s | single event | Freesound CC0, 2026-12-29, picked by title and measurement, not yet heard by zaiyh. a man's short cheerful whistle. pie: Dad on the stairs |
| `kibble_rattle` | 1.8 s | single event | Freesound CC0, 2026-12-29, picked by title and measurement, not yet heard by zaiyh. dog food poured into a bowl |
| `door_knock` | 0.5 s | single event | made here (`scripts/sfx_synth.py`), 2026-12-31, measured, not yet heard by zaiyh. three-knocks: one knuckle knock on a wooden door; place one for each knock |
| `chain_rattle` | 0.7 s | single event | made here (`scripts/sfx_synth.py`), 2026-12-31, measured, not yet heard by zaiyh. three-knocks: the door chain jumps after a knock |
| `soft_thud` | 0.5 s | single event | made here (`scripts/sfx_synth.py`). three-knocks: a child runs into her legs |
| `steam_train` | 10 s | single event | made here (`scripts/sfx_synth.py`), 2027-01-01, measured, not yet heard by zaiyh. scaredy-cat: the train coming at them on the bridge; it grows louder all the way |
| `steam_whistle` | 1.5 s | single event | made here (`scripts/sfx_synth.py`), 2027-01-01, measured, not yet heard by zaiyh. scaredy-cat: far off in s78, full in s83 |
