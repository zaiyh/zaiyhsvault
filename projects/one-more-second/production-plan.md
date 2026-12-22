# One More Second: production plan

Written 2026-12-22. Paper only: nothing below has been built, bought, filmed or tested. Goes with [shots.md](shots.md) (s1-s59) and
[emotion-plan.md](emotion-plan.md). Numbers marked (start) are first guesses to tune against the look checks.

zaiyh's bar for this video: beautiful, alive world; A1 props checked against Old Souls; fluid, fast animation; every line shown; faces that change.

## 1. Sets

Units are studs (an R6 body is about 5 tall). Every set is new, built at a fresh origin (x 40000 and up) and dressed past the frame on every side. Library parts are reused as parts, never as a whole old set.
Shared look: chunky, clean shapes with bevelled edges, mostly flat colour with one readable material per big surface. Detail sits where the lens is; the far side is soft and carried by light.

**Colour road through the video:** cold dusk hook -> bright cool school -> gold and violet street -> warm lamp-lit home -> dim warm hall -> dark blue storage with one sliver of warm light -> device white and steel edge only.

### 1A. School corridor, lost-and-found nook, locker bay, Room 12 door (s4-s13, s16-s22)

- **Layout.** Corridor 96 long x 16 wide x 13 high, running along Z. Window wall on +X (six tall windows, sills at 3.2). Locker wall on -X: 24 lockers, each 1.7 wide x 6.4 high x 1.7 deep, on a 0.4 plinth. Locker 114 is the ninth. Bench 6 x 1.6 opposite it.
  Nook at the south end: 9 x 6, counter with a glass hatch to the office, bin 4.2 x 2.6 x 2.4 in front. Room 12 door (4.4 x 8.2, wired glass top half) 14 studs north of the bay. Stairwell double door with wired glass at the north end.
- **Past the frame.** East: schoolyard with maples, a flagpole, a yellow bus. West: open doors into two dressed classrooms. South: office with a lit desk. North: stairs going up and a landing window. Ceiling: tiles, vents, tube lights, one hanging cable.
- **Materials.** Floor: checked vinyl, SmoothPlastic with Reflectance 0.05. Walls: Plaster over a painted 3.6 band. Lockers: Metal, painted. Doors: Wood. Ceiling: tile Plastic.
- **Props where the lens looks (36).** 24 lockers with vents, handles and number plates; 6 lockers with stickers; 1 half-open locker with books, mirror and a hung jacket; bin; mitten; scarf; one boot; lunchbox; umbrella; cable tangle; phone brick; counter bell; slip tray; date board; ladder; Harvest Fair banner;
  tape roll; notice board with 12 sheets; trophy case (3 cups, team photo); drinking fountain; bench; Owen's pencil tin; sketchbook; eraser; papier-mache pumpkin; trombone case; janitor's trolley; wide mop; wet-floor sign; red wall bell; wall clock; fire extinguisher; fire alarm box; recycling bin; door notice; radiator; potted fern; stack of chairs.
- **Signs.** "LOST & FOUND"; "TODAY IS MON OCT 3"; "HARVEST FAIR  SAT OCT 29"; door: "ROOM 12  MR. HARLAN" with notice "LATE? SEE OFFICE".
- **Lights.** Low sun through the six windows (the floor stripes are the look), 5 tube lights (one flickers), office lamp, trophy-case strip, exit sign.
- **Mood (start).** `corridor = { ClockTime = 8.5, Lat = -10, Brightness = 3.2, Ambient = { 118, 126, 138 }, OutdoorAmbient = { 150, 160, 176 }, Exposure = 0.1, Tint = { 240, 247, 255 }, Contrast = 0.08, Sat = 0.22, Haze = 0.8, AtmCol = { 200, 215, 235 }, Decay = { 150, 170, 200 }, Clouds = 0.2, SunCol = { 255, 240, 214 } }`. Locker scenes use the same mood in s12 and s17, exactly.
- **Always moving.** C1 one tube light flickers (Brightness from a fixed noise table on the shot clock, 4 s loop). C2 dust in the sun (30 tiny parts drifting, 8 s loop). C3 wall clock, second hand jumps once a second: **it ticks back one second in every rewind**. C4 banner and posters lift in a draught
  (two-part hinged sheets, 3 s sine, offset each). C5 janitor mops toward or away from us (walk plus 1.2 s mop swing). C6 locker kids: open, swap a book, shut (5 s loop, 2 pairs out of step). C7 maples outside sway, leaves fall (branch groups on a 4 s sine). C8 a ball bounces past the nook (s6 only).
- **Beauty shot: s4.** Beautiful because of: sun stripes running away down a long floor, blue lockers against warm sun, and depth: sticker door near, Eli and the bin in the middle, 60 studs of busy corridor behind. Moving: mop, banner, dust, trees, six students. Compare with his long white corridor with the blue floor stripe
  and red lamp (`out/ref/os_shots/sheet_03.jpg`, row 2, caption "he"): same vanishing lines; ours must have more life in it.
- **Look stills (6).** s4, s6, s8, s12, s17, s22.
- **Have / make.** Reuse from `classroom_us`: heater, windows, door swing. Make in Blender: locker (one good one, instanced), bin, bell. Catalog or Meshy only for the trombone case and trophy cups.

### 1B. Classroom, Room 12 (s11 class side, s14, s15)

- **Layout.** 40 x 32 x 13. 5 rows x 4 desks, 5 studs between columns, 5.5 between rows (seats stay 4.5+ apart). Desk top 3.2, seat 1.9. Eli in row 3 by the windows. Board wall north, windows west, door east.
- **Past the frame.** Windows: the same yard, from the other side, with a football pitch. Door: the real corridor. Back wall: coat hooks, cubbies, reading corner. Ceiling: six hanging lamps.
- **Materials.** Floor: Wood planks. Walls: Plaster, sage green below, cream above. Board: Slate. Desks: Wood tops, Metal legs.
- **Props (31).** 20 desks; 20 chairs with bags hung on them; juice cup; homework sheet; pencil; ruler; pencil pot; eraser; note; sharpener; globe; planet mobile; fish tank with two fish; teacher's desk; mug; apple; stack of tests; chalk tray; board with "7 x 8 ="; map; alphabet strip; bookcase; 30 books;
  cubbies; coats; class pumpkin; paper leaves on the window; blinds; radiator; wall clock; flag; bin with paper balls; projector; reading rug.
- **Signs.** Sheet: "HOMEWORK  Eli K."; board: "MATH TEST FRI"; poster: "THINK BEFORE YOU ACT" (a quiet joke about the button).
- **Lights.** Sun through the blinds (stripes over the desks), six pendants, fish tank glow.
- **Mood (start).** `room12 = { ClockTime = 15.5, Lat = -10, Brightness = 3.6, Ambient = { 108, 106, 104 }, OutdoorAmbient = { 146, 150, 160 }, Exposure = 0.2, Tint = { 252, 248, 240 }, Contrast = 0.08, Sat = 0.26, Haze = 0.6, AtmCol = { 220, 215, 205 }, Decay = { 190, 165, 140 }, Clouds = 0.2, SunCol = { 255, 232, 196 } }`
- **Always moving.** K1 clock second hand (ticks back in s15). K2 blinds sway, so the light stripes slide 0.3 stud. K3 fish tank: bubbles rise, two fish cross (6 s loop). K4 planet mobile turns (12 s a turn). K5 pupils write, whisper, swing feet (Mixamo sitting loops out of step). K7 trees and a kicked football outside.
- **Beauty shot: s14.** Stripes of sun down the aisle, orange juice as the only strong colour near the lens, twenty desks behind. Moving: K1-K7, twelve pupils, chalk. Compare with his warm office with blinds and rockets on the sill (video 124.9 s and 125.35 s): same sun through blinds, wood desk near the lens.
- **Look stills (6).** s11, s14 at 0.0, s14 at 1.2, s15 at 0.4, s15 at 0.8, one empty wide.
- **Have / make.** `library/sets/classroom_us` desks, mug, bookcase, globe shelf, windows: restyled. New: cup and juice, fish tank, mobile.

### 1C. Street at dusk, Maple Row (s1-s3, s23-s33, device screen)

- **Layout.** Road along X, 24 wide, 200 long. Home side is +Z: curb at z 8.3 (0.5 high), grass strip 2.5 with maples every 22, pavement 6 wide, low walls and pickets, front yards 12 deep, six brick houses with porches. Near lane centre z 4. The car comes from -X going +X. Lens only on the road looking +Z, or at the +X end looking -X.
- **Past the frame.** -X end: junction, corner shop with a lit sign, low sun glow behind it. +X end: hill, church spire. Behind the houses: back gardens, taller flats with lit windows, a water tower. Across the road (seen in the car's windows and s23's far side): five more house fronts, parked cars.
- **Materials.** Road: Concrete, dark, with painted lines (this place's Asphalt and Pavement are overridden, do not use them). Pavement: Concrete slabs, one lifted. Houses: Brick with painted Wood trim. Lawns: Grass terrain with real leaves on it.
- **Props (38).** 6 houses; 6 porches with steps; 9 pumpkins; 3 straw bales; porch swing; rocking chair; watering can; 4 mailboxes; picket fence; 2 low brick walls; 5 maples; hedges in two layers; leaf piles; 2 rakes; wheelie bins; recycling box; garden hose; sprinkler; shopping bags; bicycle; scooter; 3 street lamps; utility poles with wires;
  hydrant; drain; stop sign; "slow children" sign; 3 parked cars; THE car; red ball; Mia's bag; Eli's dropped bag; dog lead; doormats; house numbers; curtains with lit rooms behind; bunting for the fair; basketball hoop; bird feeder; weather vane; chimney pots.
- **Signs.** "MAPLE ROW"; yard sign "HARVEST FAIR  SAT OCT 29"; "SLOW  CHILDREN"; corner shop "OPEN".
- **Lights.** Low violet-gold sky, porch lights and lit windows (warm), 3 street lamps, pumpkins, and the headlamps: two SpotLights with visible beam cones, strong enough to turn a face white, frame right.
- **Mood (start).** `mapledusk = { ClockTime = 18.1, Lat = -10, Brightness = 1.0, Ambient = { 100, 96, 122 }, OutdoorAmbient = { 124, 112, 146 }, Exposure = 0.5, Tint = { 250, 230, 236 }, Contrast = 0.10, Sat = 0.30, Haze = 1.3, AtmCol = { 190, 140, 160 }, Decay = { 235, 140, 100 }, Clouds = 0.45, SunCol = { 255, 180, 120 } }`
- **Always moving.** S1 maples sway, leaves fall and skitter (branch groups on a 4 s sine, 40 leaf parts on looped paths). S2 porch lights and windows come on one by one (fixed times across the scene; the one over s33 is a cue). S3 moths round the lamps (2 parts, figure-eight, 1.5 s). S4 five birds on the wire: shuffle, one hops; they take off at the brakes.
  S5 sprinkler sweeps (3 s; thin water parts). S6 dog walker: dog pulls, sits, barks (6 s). S7 cyclist crosses the far junction (8 s). S8 a far car passes the junction (10 s). S9 pumpkin candles flicker (PointLight noise). S10 chimney smoke (3 stacked soft wisps rising, 6 s).
- **Beauty shot: s23.** Purple and orange sky low behind a row of porches, warm windows against blue shade, red ball as the one hot colour. Near: mailbox, picket, pumpkin. Middle: Mia and Eli. Far: maples, wires, flats, water tower. Moving: S1-S7, S9, S10, five neighbours. Compare with his night house with yellow windows, lavender trim and string lights
  (video 60.95-61.5 s) and his plaza with a small walker (`044`): warm windows on a cool world, ground in front, someone small in it.
- **Look stills (6).** s1, s2, s23, s27, s30, s33.
- **Have / make.** Parts from `suburb` (UtilityPole, Hydrant, StopSign, Tree, WaterTower, Bike, win(), railing()), `street_modern` (wires, Skyline), `nature/big_oak`, `dress_lights`. New: houses, car, ball, bag, pumpkins, lamps.

### 1D. Front entry and kitchen arch, evening (s34-s40)

- **Layout.** 20 x 16 x 10.5. Front door in the south wall, doormat just inside. Hooks and bench on the east wall. Kitchen arch (6 wide) in the north wall with the stove straight behind it. Hall mouth in the west wall: frame left from Eli. Stairs up in the north-east corner.
- **Past the frame.** South: the real dusk street through the open door. North: full kitchen strip (stove, window, fridge, table for TWO places). East window: neighbour's lit window. West: the photo hall. Next room through a half-open door: living room with a TV.
- **Materials.** Floor: Wood planks. Walls: Plaster, warm cream over a sage panel. Stairs: Wood. Kitchen: tiled SmoothPlastic, small bevels.
- **Props (34).** Door with letter slot; doormat; 5 hooks; 3 coats; umbrella; shoe bench; two sizes of shoes only (Mom's, Mia's); console table; key bowl; lamp; mirror; post; Mia's drawing; school calendar; stair rail; stair runner; cat bowl; cat; pot; spoon; towel; kettle; two plates laid; two glasses; fruit bowl; fridge with magnets; Mia's height chart on the arch (one name);
  ceiling fan; pendulum clock; plant; rug; curtains; toy pony; school bag hook with "MIA".
- **Signs.** Doormat "HOME"; height chart "MIA" with ages 2 to 7; fridge note "Mia dentist Thu"; hook label "MIA". Everything in this house counts two people, never three.
- **Lights.** Entry lamp and kitchen pendant (warm), stove hood light, TV glow from the next room, cool dusk spill from the open door on Eli's back.
- **Mood (start).** `entry = { ClockTime = 18.4, Lat = -10, Brightness = 0.4, Ambient = { 96, 80, 66 }, OutdoorAmbient = { 104, 98, 130 }, Exposure = -0.1, Tint = { 255, 240, 220 }, Contrast = 0.10, Sat = 0.24, Haze = 0.8, AtmCol = { 170, 130, 150 }, Decay = { 200, 130, 110 }, Clouds = 0.4, SunCol = { 255, 180, 120 } }`
- **Always moving.** E1 pot steam (3 soft wisps rising and fading, 3 s). E2 ceiling fan, and its shadow on the wall. E3 TV glow in the next room: colour steps through a list of 12 every 0.4-1.2 s. E4 kitchen curtain breathes. E5 cat: jumps off the stairs, rubs the bench, goes to Mia. E6 coats swing and settle after the door. E7 leaves blow in and settle. E8 clock pendulum (1 s).
- **Beauty shot: s34.** The door opens on a violet street and the frame fills with amber: two colours, one doorway. Near: console and lamp. Middle: Mia running, Eli on the mat. Far: porch lights across the road. Moving: E1-E7. Compare with his boy coming through the lit door (`055`) and the amber birthday room (`014`): door as light source, amber walls full of small framed things.
- **Look stills (6).** s34, s36, s37, s38, s39, s40.
- **Have / make.** `living_room` and `houses` kit (door, stairs, window) restyled. New: height chart, hooks, stove front.

### 1E. Photo hall (s41-s45)

- **Layout.** 32 long x 7 wide x 10.5 high, from the entry (east) to the bedroom door (west). Photo wall on the north side: TWO, FIVE, SEVEN with centres at 4.4 high, 3.4 apart, TWO nearest the entry; TWO is the big one (3.0 x 3.8 with frame). Console and lamp opposite. Window at the entry end.
- **Past the frame.** East: the lit entry with Mom and Mia in it, always. Window: branches, street lamp. Two closed doors on the south side with light under one.
- **Materials.** Floor: Wood with a long red runner. Walls: Plaster over dark Wood panelling to 3.4. Frames: Wood, bevelled.
- **Props (27).** Photos TWO, FIVE, SEVEN; 6 small frames (Mom, grandma, Mia's hand print, cat, beach, Mia's certificate: no boy anywhere, and even spacing, no gap); lamp; console; vase with dried leaves; doily; drawer with a key; runner; night-light; wall sockets; coat rail; laundry basket (Mia's things); toy car (pink); umbrella stand; window; curtain; radiator;
  ceiling lamp; smoke alarm; panel trim; bedroom door; brass handle; pale outline of a name sign; second door; third door; plant.
- **Signs.** Small plates under the frames: "MIA, 2", "MIA, 5", "MIA, 7". Door: no words, only the pale outline.
- **Lights.** Two small lamps low and warm, picture light over TWO, warm spill from the entry, blue window.
- **Mood (start).** `hall = { ClockTime = 19, Lat = -10, Brightness = 0.2, Ambient = { 74, 60, 52 }, OutdoorAmbient = { 84, 84, 116 }, Exposure = -0.1, Tint = { 255, 236, 214 }, Contrast = 0.12, Sat = 0.18, Haze = 0.6, AtmCol = { 140, 110, 130 }, Decay = { 150, 110, 110 }, Clouds = 0.4, SunCol = { 220, 170, 150 } }`
- **Always moving.** H1 window curtain breathes. H2 lamp flickers very slightly (2%, 5 s). H3 TV glow and kitchen steam at the far end, with Mom and Mia moving in it. H4 frames rattle as he passes and settle. H5 the cat walks through at floor level. H6 branch shadows slide on the wall (branch model outside, 4 s sine). H7 dust in the picture light.
- **Beauty shot: s41.** Two dark panelled walls leading to one small bright room with a mother and child in it, and the boy walking away from it at us. Near: big photo. Middle: Eli. Far: the warm pair. Moving: H1, H3, H4, H6. Compare with his crib ward (`000`): two rows leading the eye to one lit point.
- **Look stills (6).** s41, s42 on FIVE, s42 on SEVEN, s43 at 1.2, s44 at 1.2, s45.
- **Have / make.** Walls and doors from `houses`. Photos are renders of our own cast (section 2).

### 1F. Storage room that should be his bedroom (s46-s59)

- **Layout.** 18 x 20 x 10.5. Door in the south wall (5 x 8.6: The Man, 1.12 scale plus hood, nearly fills it). Box bed 5 x 9.5 against the east wall, headboard end north, 5 studs in from the door line. Nightstand and dead lamp by the pillow end. Black window in the north wall. Closet west. The room opens on the window side for the lens (wall panel comes out).
- **Past the frame.** South: the real hall with its light. Window: garden, bare maple, street lamp, a lit window far away. Closet: rails with covered coats.
- **Materials.** Floor: Fabric carpet. Walls: Plaster with faint striped wallpaper. Boxes: Cardboard. Ceiling: Plaster with a hairline crack.
- **Props (33).** 14 boxes in four sizes; tape; 4 carpet dents with a clean rectangle between them; pale headboard mark on the wallpaper; nightstand; dead lamp; alarm clock stopped at 8:30; sheeted chair; sewing machine; rolled rug; ironing board; Christmas tree in a bag; crib side panel; baby mobile; baby clothes; pony toy; suitcase; paint tins; stepladder; fan heater; stack of magazines;
  curtain; curtain rail; bulb on a cord; closet door; covered coats; hangers; picture frames face to the wall; vacuum cleaner; box of cables; a jar of buttons; spider web; skirting board; socket; plaster dust.
- **Signs (Mom's handwriting).** "MIA BABY CLOTHES"; "XMAS"; "TAXES"; "SPARE ROOM - SORT". Nothing with his name.
- **Lights.** One hard sliver of hall light (dies in s52), blue window, device. After s52: device from below, cold window edge on steel, nothing else.
- **Moods (start).** `storage = { ClockTime = 20, Lat = -10, Brightness = 0.1, Ambient = { 44, 46, 60 }, OutdoorAmbient = { 60, 68, 100 }, Exposure = 0.1, Tint = { 232, 236, 255 }, Contrast = 0.14, Sat = 0.10, Haze = 0.4, AtmCol = { 90, 100, 140 }, Decay = { 80, 80, 120 }, Clouds = 0.5, SunCol = { 170, 180, 220 } }`;
  `storagedark` = the same with Ambient { 32, 36, 48 }, Exposure 0.25, Sat 0.05, Tint { 226, 238, 244 }.
- **Always moving.** R1 curtain moves in a draught. R2 dust in the sliver (24 parts, 9 s). R3 a moth at the hall light, then at the device. R4 branch shadows on the wall. R5 bulb cord sways (3 s). R6 mobile turns after it spills. R7 a passing car's light crosses the ceiling (once in s51). R8 device rings turn and pulse (1.2 s). R9 plaster dust falls after the shake. R10 cloak hem and folds move (6-strip cloak on delayed sines).
- **Beauty shot: s46.** Almost black, one blade of warm light cutting over a bed made of boxes, a small boy walking into it. Near: boxes. Middle: Eli. Far: hall, photos, warm kitchen, tiny Mia. Moving: R1-R5. Compare with his dark room with one hard doorway of light (`055`, 0.0 s).
- **Look stills (6).** s46 at 0.3, s46 at 2.0, s48, s51, s55, s59 at contact.
- **Have / make.** Walls, door, window from `houses`. Everything on the floor is new; boxes from one Blender box in four sizes.

## 2. Story props, each with its Old Souls test

**How I will test each one:** one still of our prop in its set light, at the size it has in its shot, next to the named Old Souls frame, both at 270 px wide. It passes only if every line of its test is a yes. If not, it is rebuilt before it goes in a shot.
General pass marks from his frames: shape reads in half a second; edges bevelled, never razor sharp; 3-6 colours; two levels of detail (big shape, then a few real parts such as rivets, slots, labels); flat painted colour, no noisy photo texture; big enough against the hand (his watch is as wide as the arm).

| prop | build and rig | Old Souls reference, what his looks like | pass / fail test |
|---|---|---|---|
| **The button** | Blender. Three interlocking bevelled steel rings (outer 1.5 across), black domed button 0.6 with 0.12 of travel, flat screen 0.95 x 0.7 folding out from behind. Rings spin on three hinges, screen is a SurfaceGui. Bare back | The 4:11 watch (`056`; video 70.67 s): chunky lavender-white case with bevels, dark screen, mint digits, wider than the wrist | Rings count as three on a phone? Button is clearly pressable? Screen picture readable at 270 px? Bigger than his hand? No writing? |
| **Lockers, blue and green** | Blender, one mesh, door hinged, 5 vents, handle, plate, dents at kick height. Colour is one property: blue 46,96,170; green 58,128,84. Scratches E.K. modelled as bare-metal grooves 0.9 high at Eli's head height | No lockers in the story, nearest: chamber wall panels (video 143.75 s and 144.6 s): painted metal, one clean seam, rivets in the corners, 5 black slots, a big yellow number | Vents, seam and rivets as clean as his panel? Number readable? Blue and green told apart in grey-scale and in colour at phone size? E.K. readable in s13 and s22? |
| **Key tag 114** | Enamel disc 0.55, blue, white 114, on a key and ring; swings | Name plate on the desk (`sheet_03`, row 1, "I"): simple shape, two colours, big letters | Reads "114" at phone size? Same blue as the lockers of s12? |
| **Lost-and-found bin** | Painted wood crate on wheels, stencilled words, contents as single good models | Hospital cribs (`000`, `004`): simple tub, thick rim, wheels, a few clear things inside | Can I name five things in it? Rim thick, not paper thin? |
| **Room 12 door** | Hinged slab, wired glass, brass handle, latch tongue that drops, notice on two pins that swings | Blue door in white trim (`055`) and the dark office door (`087`): thick leaf, deep trim, hard light through it | Leaf looks heavy? Trim deep enough for a shadow? Latch visible in s8? |
| **Wall bell** | Red dome 1.3, hammer on a hinge, 12 hits a second; same motion played backward in s10 | Red corridor lamp (`sheet_03`, row 2, "he") and round gauges (row 5, "in"): one bright round thing on a plain wall | Hammer readable at phone size? Backward looks different from forward (hammer leaves first)? |
| **Desk, homework, cup, juice** | Cup: chunky 0.9 x 1.1 with an orange band. Juice: one flat sheet with a bevelled edge that grows along a fixed outline (shape 0 to 1), six drops, ink bloom as a second layer. Reverse = the same value going 1 to 0 | Office desk with mug and notepad (`102`; `sheet_03` row 1, "I" with the notepad): thick warm wood, white mug with a blue band, a few big objects | Cup as solid as his mug? Juice reads as liquid with an edge highlight, not a flat orange decal? Page words readable? |
| **Ball** | Rubber, 1.1, red with one white band so the roll shows. Position from a path, spin from distance | No ball in his videos. Nearest: the yellow globe on the office sill (video 124.9 s): perfect round, one highlight | Roll and spin match? Pops against the road? Band visible at the closest point of s24? |
| **Mia's bag** | Teal, rounded, orange grab loop 0.5 thick on a 3-piece hinge: hanging, swinging, taut | No school bag. Nearest: suit packs (`029`, `sheet_02` row 3): chunky block with straps, buckles, two colours | Loop readable in s3, s29, s32? Goes truly straight when pulled? Sits on the back, no gap? |
| **The car** | Blender. Boxy 1980s sedan, 15 x 6.4 x 5.2, dark teal, driver inside, wheels turn, body pitches 5 degrees, headlamps with SpotLights and beam cones | The father's blue car (video 67.6-68.5 s): boxy, flat panels, one paint colour, two bright rectangle lamps, black grille, open glass with the driver readable inside | Reads as a car in 0.3 s? Driver visible? Lamps the brightest thing in frame? As good as his from the front three-quarter, and wheels better? |
| **Photos TWO, FIVE, SEVEN** | Our own renders. Mia's rig at scale 0.55, 0.75, 0.92 with three outfits and hair lengths, filmed on small corners of our sets, given a warm print grade and a white border, put on a SurfaceGui behind a glass sheet | ORBIT cover in a bevelled dark wood frame with a pale mat (`019`), and the small child drawings on the nursery wall (`010`) | Frame as thick and bevelled as ORBIT? Age clear without the plate? The empty place beside her noticed by someone who is asked "what is odd?" |
| **Box bed** | One bevelled cardboard box in four sizes, taped, marker labels, one split corner; top box opens for the fall | No cardboard boxes. Nearest: the stacked green bundles on the hospital bed (`sheet_01` row 1, "when"): soft-edged blocks piled in a bed's shape | Seen for half a second, does it say "bed made of boxes"? Labels readable? Edges soft, not perfect cubes? |
| **Front door, stove, pot** | Door as Room 12's, painted red outside. Pot 1.4 with a lid and spoon | Blue house with lavender trim (video 60.95 s); nursery ward cabinets | Door reads as a home, not a school? Steam seen but soft? |
| **Mask, hood, cloak, gauntlets** | Section 3. Gauntlet fingers hinged | Astronaut suits and helmets (`029`, `sheet_02` row 2 and 3): thick plates, rims, panels, scratches, a face hidden behind a hard shell | Is it the best model in the video? Steel shows edge light and dark, never flat grey? Every finger separate in s58? |

**Photo contents.** TWO: garden, summer; Mia up in the air laughing, arms out, cut at the waist by the bottom of the picture, nobody holding her. FIVE: Mia alone on a two-seat swing, the other seat empty and a little lower, as if just left. SEVEN: porch, first school day, Mia with a slate "FIRST DAY", standing left of centre with a boy-sized space beside her.
Eli is in none. His reflection in the glass does fall in the empty place each time (a see-through copy of his rig behind the glass, 15%).

## 3. Cast

All are real Roblox avatars on R6, 3D shoes and hair, layered clothes, one face accessory swapped per state. Talking faces come in three mouths. Swap through the per-shot table already used in Back Row and The Well (`EMO`, `EMOFACE`).

| who | look | height | faces needed | jobs |
|---|---|---|---|---|
| **Eli**, 11, the boy | The recurring main character: his face, brown eyes, hair and slim body unchanged (`assets/main_character/eli.md`). New: navy school blazer, white shirt, burgundy tie, grey trousers, 3D sneakers. **Needs zaiyh's yes** | 0.92 | School and street: neutral, happy, worried2, worried_talk, shocked2, sad2, strained, set-jaw. Home on: the 11 states in emotion-plan.md. The library has no happy, happy_talk or relief for him yet | carries the video |
| **The other Eli** | identical rig, clothes and faces | 0.92 | shocked2, worried2 | device screen, window reflection |
| **Mia**, 7 | yellow raincoat over a grey school dress, two plaits, teal bag with an orange loop, red boots | 0.78 | happy, happy_talk, worried2, worried_talk, shocked2, puzzled | runs, points, hugs. Toddler and five-year-old versions for the photos |
| **Mom** | rust cardigan, apron, loose bun, soft tired eyes, slippers | 1.0 | startled, warm, concerned | cooks, hugs, asks. Kind in every frame |
| **Owen**, the friend | same uniform, green hoodie under it, round glasses, curly dark hair | 0.92 | neutral, neutral_talk, one brow up | draws robots |
| **Mr. Harlan** | brown suit, tie, moustache, grey side parting | 1.04 | flat, puzzled | shuts the door, writes on the board |
| **The Man** | see below | 1.12 | none: steel | steps, points one finger, catches |
| **Driver** | cap, jacket | 1.0 | shocked2 | brakes |

**The Man (Dr. Doom, zaiyh's pick).** Search the Roblox catalog, characters and bundles first, then parts: "doctor doom", "doom armor", "latveria", "iron mask", "steel mask villain", "medieval knight gauntlet", "green hooded cloak", "green cape hood". Take the best full avatar and check three things: mask readable with a hood, cloak not flat, hands armoured.
Fallback, built from parts: dark green hood and six-strip cloak with gold clasps, riveted steel mask with rectangular eye slots and a grille, steel chest and leg plates under a green tunic, belt, and our own hinged gauntlets. The gauntlets are ours in both cases: no catalog hand can close on a wrist. Meshy can make a mask or cloak if needed (about 35 credits each, ask zaiyh first). I have not searched the catalog.
Voice stays the deep read already made (81 Hz).

**Background people, each with a job.** Corridor: janitor, office clerk, two banner girls (later the pumpkin girls), trombone boy, two card traders, fountain boy, shoe boy, umbrella girl, papers girl. Classroom: twelve pupils (laugher behind Eli, hand up, two note passers, sharpener, yawner, fish watcher, five writers).
Street: watering-can neighbour, pumpkin woman, raking dad with two kids, bin man, dog walker with dog, cyclist, birds. Home: cat. All wear full outfits and 3D shoes; none looks at the lens; none crosses in front of a face.

## 4. Effects and rigged moments

Rule from the last videos (lessons.md, Eyes Down): ParticleEmitters do not show in the frame recorder. Smoke, steam, dust and leaves are therefore camera-facing picture cards with real smoke, dust and leaf textures, driven by the shot clock, so they are the same on every take and can run backward. They are never solid parts or balls (rejected on Shield Summon). Everything else below is rigged parts and lights on the same clock. One still is recorded before any effect is built in full.

| moment | how it is made | phone check |
|---|---|---|
| **Press flash** (s3, s9, s15, s28) | Copied from the watch press (video 70.73-71.27 s): frame 0 plunger down and 10 short white spikes at full, gone by frame 10; one thin pale ring grows from 1 to 6 studs in 0.5 s and fades; rings of the device snap a third of a turn; light on his chin and the ground | Can I tell the exact frame it was pressed? Face never covered? |
| **Rewind** (s10, s11, s15, s28) | No colour filter, no scan lines. Everything on the clock runs at -1.4x: people, bell, dust, leaves, birds, clock hand. Eli stays forward. Start: one still beat of 2 frames. End: a jolt, everything overshoots 3% and settles | With the sound off, does a stranger say "time is going backward"? |
| **Blue to green** (s16, s17) | No effect. One property on the lockers | Overlay s12 and s17: only paint differs |
| **Headlight sweep** (s1-s3, s27-s30) | Two SpotLights, two soft beam cones (10%), long shadows. Key on faces capped so skin keeps its shape | Eyes and mouth still readable when lit? |
| **Brakes** | wheels lock, body pitches, 8 soft smoke wisps (picture cards with a real smoke texture), two dark tyre lines that grow | Smoke behind the car, never over Mia |
| **Tears** | wet lower lid is in the face picture; one small drop part for s44 only | Seen in s44, not in any other shot |
| **Device screen** (s48-s50) | Pictures filmed first on our own sets, shown as frames on the screen; static is 6 frames; three panels in s50 | Each panel understood in 0.5 s at 270 px? |
| **The other Eli in the window** (s51) | Second rig outside the black pane, lit white from the right, 50% | Face of the real Eli wins the frame? Someone sees the other one without being told? |
| **Floor shake** (s52) | Two hits, not a tremble: floor parts and all props jump 0.2, lens follows 0.1, dust falls, box tips on its edge and bursts, bulb pops, hall light off in 2 frames | Three things in order: shake, box, dark? |
| **Three boys on the armour** (s57) | Three faint moving pictures projected as textures on cloak and chest, 40% at most | Still reads as steel and cloth? |
| **Mask edge light** (s54, s58) | One cold strip light behind and one weak fill 5+ studs away. Steel mid grey, never clipped | No pure white on it? |
| **Contact and black** (s59) | Section "The wrist grab" in shots.md. Black is a straight cut, no flash | Frames 45, 52, 55 at phone size |

## 5. Sound

Voice first; everything else at least 12 dB under it. Times are voice times.

| sound | lands on | source |
|---|---|---|
| street air, wind, far car | s1-s3, s23-s33 | vault: `room_tone`, `wind_soft`, `car_pass` |
| brake squeal | "car" 1.41, "Brakes" 34.77 | to source |
| car horn, short | "Headlights" 35.26; tiny, from the device 64.4 | vault: `car_horn` |
| heartbeat, two beats | "one second" 2.25; again under s59 | vault: `heartbeat` |
| device click + ring spin | s3 3.6, "button" 12.09, "pressed" 19.26, "Click." 35.80, three times from 67.1 | vault: `click`; ring spin to source |
| rewind breath, short, dry | after each press | make it: the real scene sound reversed |
| corridor | s4-s22 | vault: `school_hall`, `footsteps_hall` |
| cables, thing dropped in the bin | 5.9 | vault: `plastic_snap`, `metal_clatter` |
| school bell, electric | "bell rang" 9.46-9.62 | to source (`school_chime` is a melody, `alarm_ring` is a phone) |
| the same bell backward | "rang backward" 13.0-14.0 | make it: reversed |
| door shut, latch, palms on glass | "door" 11.03; reversed at 14.4 | door body to source, vault: `key_lock` for the latch |
| locker boom, slams | 12, 20.8 | vault: `locker_slam` |
| class murmur, chalk | s14-s15 | vault: `classroom_chatter`, `marker_write` |
| cup, juice, juice backward | "spilled" 17.82, 19.4 reversed, catch 19.88 | to source |
| knuckles on metal | "paint" 22.69 | to source |
| key scraping metal | "scraped" 28.36 | to source |
| ball bounces, roll | 30.2, 30.83, 31.0-32.1 | to source |
| running shoes | 33.5, 34.8 | vault: `footsteps_hall`, sped up |
| strap snap, cloth | "caught" 37.50 | vault: `cloth_rip` cut short, `whoosh_short` |
| car tearing past, birds | "off" 38.77 | vault: `car_pass`; wings to source |
| front door, coats, bag drop | "home" 43.25 | vault: `door_creak` short, `thud_pile` soft |
| pot, TV in the next room, clock | s34-s45 | to source (pot, TV murmur, tick) |
| **near silence** | the two breaths, 50.5-51.5 and 58.9-59.7 | only pot, clock and TV stay |
| frames rattling | 52.9-55.7 | vault: `plastic_snap` very low |
| bedroom door | "opened" 59.95 | vault: `door_creak` |
| device wakes, hum | "lit" 63.43 | vault: `electric_crackle` very low; hum to source |
| low rumble, box, bulb | "floor shook" 71.84-72.1 | vault: `boom_deep`, `wood_collapse`, `thud_pile`; bulb pop to source |
| armoured steps | 73.1, 78.2, 79.3, 81.0 | vault: `thud_pile`, `metal_clatter` layered |
| music-box note | 73.3 | to source |
| steel closing on the wrist | "caught" 81.73, last squeeze 82.07 | to source: one hard short clamp |
| black | "wrist." 82.10 | everything stops but the voice, then 1.6 s of nothing |

Music: placeholder bed only (`dark_drone` low from s46) until zaiyh gives the track. Do not use the riser, warrior_risers, transition, bell_pop, magic_shimmer or pop_b files.

## 6. Questions for zaiyh

1. **Is the boy Eli, in a navy school blazer?** Suggested: yes. Same face, hair and body, only the clothes change.
2. **The last half second.** The steel hand closes on "caught", we see his face change for 0.37 s, then black on "wrist". Suggested: yes. The other way is black the instant they touch, with no reaction.
3. **The Man's look.** Suggested: best Doom avatar from the catalog, with our own moving steel hands on it. If nothing there is good enough, we build the look, and Meshy credits may be needed (asked again before spending).
4. **Clue: a blue 114 key tag he keeps in his pocket, and E.K. scratched in the same place on the blue and the green door.** Suggested: yes to both.
5. **A blurred glimpse of the mask behind the stairwell glass during the locker scene (s21)?** Suggested: yes, small enough that most people only see it on a rewatch.
6. **Music.** Suggested: quiet placeholder until he sends the track.

## 7. Time budget

About 1:24, so between the 1-minute and 2-minute columns of MASTER-PROMPT 5b.

| stage | hours |
|---|---|
| script and voice (done; re-timing only) | 0.5 |
| sets and look (six sets, mostly from kit parts) | 1.4 |
| cast, animation, shot plan | 0.9 |
| V1 first-scene clip | 0.5 |
| other scenes, checks, V2 | 1.05 |
| sound, final recording (about 40 min unattended), V3 | 0.4 |
| **total** | **about 4.75** |

**This video will likely run over that.** Not in the table: setting up the new computer, the Doom search and the gauntlets (about 0.75 h), the wrist-grab test (about 0.5 h), prop tests beside Old Souls frames (about 0.75 h), and the moving-world loops for six sets (about 0.75 h). Honest total: about 7.5 hours. These are estimates, not measurements.
Cheapest cuts if it must be shorter: s11 class side filmed in the corridor set, FIVE and SEVEN as still renders only, storage and hall built as one piece.

**Build order.** 1 The button and the car. 2 Street (it is V1: s1-s3). 3 Wrist-grab test on grey. 4 Corridor and lockers. 5 Classroom. 6 House (entry, hall, storage as one building). 7 Photos and screen pictures, which need the sets above.
