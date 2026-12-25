# Tern Bay: the town Memory Shop happens in (plan on paper, 2026-12-25)

Written after zaiyh's plan yes, while Studio was recording Streetlight. **Nothing is built.** Map: `town-plan.jpg`
(drawn by `studio/draw_plan.py` from `library/sets/tern_bay/plots.py`, the same list the layout pass builds from).
A new town, not Wickham: daylight, painted boards, the sea. Built at its own spot in the shared place (x = 60000).

## How the town grew (this is what makes the layout)
A small bay, sheltered by a rocky headland on the east. Fishing came first: the stone quay, the pier, the boat sheds.
The first homes stood in one row on the lip above the quay so every window could watch for the boats: Sea Row. One
street was worn straight up from the quay to the chapel on the hill, and the shops grew along it: Shop Street. Later
families built a second row higher up where the gardens could be long: High Row. The boy lives at its east end; his
Dad built the biggest shed in town at the bottom of their garden, for nets and boat gear.

## The ground
Three flat terraces joined by grass banks, so every acted beat stands on flat ground. Sea surface 0.
| Where | z | Ground | What stands on it |
|---|---|---|---|
| The quay | 0 to 26 | 3 | pier, harbour clock, fish market, net loft, boat sheds |
| Bank | 26 to 66 | climbs 3 to 10 | grass, paths, washing lines, gorse; Shop Street runs down it (the ride, s23-s24) |
| First terrace | 66 to 200 | 10 | Sea Row (10 homes), Shop Street (12 shops) |
| Bank and steps | 200 to 216 | climbs to 16 | stone steps on the line of Shop Street |
| Second terrace | 216 to 300 | 16 | High Row (18 homes), the boy's house, Dad's shed |
| Third terrace | 316 on | 22 | chapel and bell tower, three cottages, allotments, then the hills |

## Numbers it is built to (from `layout-vs-old-souls.md`)
- Shop Street: 16 of road, 3 of pavement each side, 22 between the two front lines. Six shops a side, each 16 wide,
  2 between them, fronts on one line.
- Shop front: door 6.2 high; sign band with its bottom 8 up, 1.7 tall; window sill 1 up.
- Sea Row and High Row: homes 20 wide in even rows, fronts on one line, side passages between.
- The pier: 10 wide, 72 long, a T-head at the end. The harbour clock stands 22 high at its root.
- Dad's shed: 32 x 18 x 14, the only big shed; four ordinary 8 x 6 sheds in other gardens so it reads as big.

## Places and who they belong to
| Place | Who | What their place shows |
|---|---|---|
| **Dunn's** (Shop Street, west side, third up) | Mr. Dunn | bay window with one red bike in it, bench by the door, OPENS AT NINE card, brass bell; deeper than its neighbours so the jars run to the back wall. Faces east: the morning sun comes in the window |
| Hale's Chandlery | the Hales | rope coils, storm lamps, oilskins on a rail outside |
| The Kettle | two sisters | tea room, two tables on the pavement, a chalk board |
| Last & Sole | the cobbler | boots in the window, a bench and last by the door |
| Post office | the postmistress | a pale blue post box, parcels, a notice board |
| Barber | the barber | a striped pole in blue and white (no red), a chair seen through the window |
| Fishmonger | E1 | marble slab under an awning, FRESH TODAY, crates of ice |
| Greengrocer | E2 | crates stepped out onto the pavement, a scale |
| Purl, the wool shop | E3 | what Dunn's window looks at: wool in baskets, a cat on the sill |
| Bookshop, ironmonger, sweet shop | E4-E6 | books on a trestle; buckets and brooms; jars of sweets (none red) |
| Sea Row 1-10 | net mender, retired pilot, boat builder's family, a widow, two crab men, harbour master, schoolteacher, a young couple, the trawler's mate, the fish market keeper | each front door a different pastel; nets, pots, a telescope, a pram, window boxes |
| High Row | eighteen households | long back gardens with canes, hens, washing; one has a swing |
| **The boy's house** (High Row, east end) | Toby and his Mum | butter-yellow boards; a kitchen at the back whose window looks straight at the shed; table laid for two; school bag on the peg |
| **Dad's shed** | Dad, once | sky blue, white door; inside, exactly forty red bikes, his bench, net hooks, yellow oilskin |
| The quay | everyone | harbour clock, pier with boats and ONE empty mooring (Dad's), the three fishermen's corner outside the net loft, open fish market, two boat sheds |
| Chapel and bell tower | the town | the top of the skyline when you look up Shop Street |
| Lighthouse | the town | on its own rock island straight out from Shop Street (moved 2026-12-25: on the headland it was out of frame), so it closes the view down the street |
| Breakwater | the town | shelters the pier |

## What you see from the story's wides
- **Down Shop Street (s6 "In my town,")**: shop signs both sides, the street dropping to the quay, the pier and clock,
  the lighthouse on its rock, open sea (lens about 18 above the road; at eye level the slope hides the water).
- **Up Shop Street**: the steps, High Row's roofs, the chapel tower, pine hills.
- **The pier at six and seven (s25-s29)**: boats on both sides, one gap, the town stacked up the hill behind in three rows.
- **The garden (s33)**: the kitchen's warm window, the path, bean canes, the big blue shed, the hill behind it.

## What stops it looking procedural or empty
- Every home has its own colour, roof detail and one thing its people left outside; the placing stays in rows.
- Between the rows: grass banks with worn paths, gorse and tree clumps, allotments, a beach on the west side.
- Live things that need no cast in every view: gulls, chimney smoke, washing moving, boats rocking, a cat, the clock.
- Edges are broken: weeds at wall feet, sand blown onto the quay, moss on the sea wall.

## Risks I am flagging before building
- Shop Street's lower end runs down the bank at about 1 in 6. Only the bike ride uses it; nobody walks on it in a shot.
- The scripts in `library/sets/tern_bay/` (land, common kit, layout pass) were written without Studio and have not
  been run. The first run will need tuning.
- No reference frame shows a harbour, so the first thing zaiyh sees is the plain layout beside his frame 00008.
