"""Rebuilds ../shots.md. Edit rows here, run from the vault root, then scripts/plan_count.py --write."""
import io
H="shot | words | s | size | lens | who / set | must be seen | who does what (notice, act, react) | also moving | light and colour | sound | reference | hard?".split(" | ")
R="""I pulled the monster's head off,|F|2.6, 3/4 from the right so his face shows past the head on frame 0, rolled 15 degrees, level by frame 6|Boy, suit / GARAGE|the monster head coming off, the boy straining behind it|Boy on a crate behind, arms through the head, heaves it up and staggers back with it|steam puffs from the neck, lamp swings|teal dark, lamp right behind the head|soft pop of cloth, squeak|R29, R01|HARD
and my dad was inside.|M|3.4, front|Dad, boy behind / GARAGE|Dad's sweaty face on the monster's body, the button-eyed head beside it|Dad blinks, sees the boy, freezes; the boy still hugs the empty head, its button eye facing us|steam, hair springing up|warm lamp on his face||R16|
"Don't tell Mum," he said.|C|4.0, 3/4 left|Dad / GARAGE|Dad's guilty face|leans right into the lens, eyes slide to the house door and back|lamp swinging, shadow sliding|same, closer|distant door|R09|
Every Friday, a monster|W|3.0, low across the seats|Suit, crowd / SQUARE|the monster stomping past the town hall|suit stomps in on wide steps, kicks a fruit cart over|oranges rolling, flags, people jumping up|full bright day after the dark garage|stomps, crowd gasp|R31|
attacks our city.|M|2.4, looking up, tight on its chest and head against the sky|Suit / SQUARE|the suit roaring, two round eyes on the ridge beside its horn|suit rears up and roars; behind it on the bare ridge two big round eyes rise, blink once and duck|its loose horn wobbles, a hat flies past|bright, clean sky|roar, squeals|R01|
Captain Bolt punches it,|F|2.8, side-on|Bolt, suit / SQUARE|the punch|Bolt lands from a step, winds up; white burst; the suit is already flying back, one foot in the air|burst rays, cape whip|white burst, yellow against purple|thud|R29|HARD
and everybody pays him.|W|5.5, looking down|Bolt, crowd / SQUARE|money raining on Bolt|Bolt turns on the spot with his arms wide; crowd throws coins and notes|notes fluttering, coins bouncing|bright, gold glints|cheer, coins|R31|crowd
But Captain Bolt|C|3.9, just under, front|Bolt / SQUARE|the hero's mask and big chin|chin up, turns to his good side, one tooth glints|cape edge in the wind|sun behind his head||R28|
is my Uncle Ray,|M|3.4, front|Ray, mask up on his forehead / GARAGE|the same chin eating a sandwich|mask shoved up, mid-bite, sees us, stops chewing|lamp swinging, crumbs|back to the teal garage|bite|R40|
and the monster is Dad in a suit.|F|3.2, from the door|Dad, Ray, boy / GARAGE|headless suit counting money beside Ray|Dad in the suit deals notes in two piles; boy in the doorway tips his head and taps one foot; both men look up|chart WHO WINS on the wall, lamp|teal with one warm pool|notes|R28|
Then Dad broke|F|2.6, side|Dad in the suit / GARAGE|his foot shooting off on the skateboard|starts with one foot already on the board; it shoots away, arms wheel, he tips back|mug flying|teal|wheels|R43|fall
his leg.|I|1.6, at the cast, Dad's face behind it|Dad / LIVING ROOM|the big white cast with OOPS on it|the cast is down on its cushion with OOPS already on it; Dad winces behind it|crisps still bouncing|honey warm|thump|R30|
So this Friday,|W|3.4, from the kitchen side|Dad, boy / LIVING ROOM|a lazy day at home|both slump on the sofa in time, share the crisps, telly flickering; calendar shows FRIDAY ringed|telly light, curtain|honey warm|telly murmur|R15|
there was no monster.|I|4.2, level with the hook|Suit / LIVING ROOM, by the door|the empty suit on its hook|the suit turns slowly on its hook, stiff as a costume; the boy throws a crisp and it bounces off the nose|one arm swinging|a window beam on the purple||R08|
Boom.|F|2.4, rolled 12 degrees|Dad, boy / LIVING ROOM|both thrown up off the sofa|both leave the sofa, crisps in the air, heads snap to the window|dust, pictures tilt, lamp falls|light dips to blue|deep boom|R43|
Outside,|M|3.3, from outside the glass|Boy, Dad behind on one leg / LIVING ROOM window|his face at the window going white|boy slaps both arms on the glass, mouth opens; Dad hops up behind him|purple reflection climbs across the glass|blue shade falling over him|glass rattle|R07|
a monster was climbing|W|3.0, low, looking up|Real monster / SQUARE|a giant monster on the town hall|hauls itself up the tower, arm over arm, tail knocking flags|bricks falling, pigeons bursting out|storm-blue shade, bright sky behind it|stone cracks, wings|R46, R01|HARD
the town hall.|I|clock height, drone side|Real monster's hand, clock / SQUARE|the clock bending in its hand|the giant hand closes on the clock and it folds; the hands spin|sparks, glass|purple against cream|metal groan|R29|
And Uncle Ray was running|W|2.6, side-on, tracking with him|Bolt, real monster's foot / SQUARE|tiny hero running left to right toward a giant foot|sprints left to right; the giant foot stands on the right, taller than he is|crowd running the other way, papers, cape out behind him|he is the only yellow, in the bright pool|running steps|R23|HARD
straight at it, waving.|M|3.0, 3/4 front, tracking back, the giant foot at the right edge|Bolt / SQUARE|Ray waving like it's a friend|still heading right, waves one arm high over his head, big smile, chin up to it|cape, bricks landing behind him|shade edge crossing him|"oi" from far off, low|R46|
He thought it was Dad.|M|3.4, inside, beside Dad|Dad with his cast close on the left, Ray outside on the right, half the frame high / LIVING ROOM window|Dad seeing his brother wave at the wrong monster|Ray waves up at the giant outside; Dad inside looks from Ray to his own cast, eyes go wide|curtain, purple fur sliding past behind Ray|warm inside, blue outside|knocking on glass|R07|HARD
So I put on Dad's suit,|F|2.8, front|Boy, suit / LIVING ROOM|his brave face inside the monster head|already in the suit, sleeves past his hands; he pulls the big head down like a hood and it stops on his forehead, face showing, jaw set|empty hook swinging, one loose sleeve end swinging|beam on purple|cloth, thump|R39|HARD
ran out there,|W|3.0, low in the square|Boy in the suit / SQUARE|a small floppy monster running|bursts through the door, face showing under the hood; trips once, keeps going, three quarters the height of the grown-ups he passes|door swinging, crowd parting, tail bouncing behind|out of warm into blue shade|flapping feet|R47|
and roared.|F|2.0, low, looking up at him from in front|Boy in the suit / SQUARE|a small boy in a monster hood roaring his hardest|plants his feet, both arms up, eyes shut, mouth wide under the hood of teeth; the roar comes out as a squeak|fur shaking, one leaf falls|rim light from behind|small squeaky roar|R31|
The real monster|C|high, level with its face|Real monster / SQUARE|the giant face turning|its head is already coming round; its eyes find him and widen|breath cloud|storm blue, wet eyes bright|low breath|R46|HARD
stopped.|W|2.6, low, beside the boy, both in profile|Boy in the suit, the real head and one hand / SQUARE|the same face, tiny and giant, nose to nose|nose to nose, both still; he leans back, face showing under the hood, and swallows|one brick rolls to a stop|a gap of light between the two|sound drops out|R23, R32, R20|HARD
Then it picked me up,|F|rising with the hand|Boy in the suit, giant hand / SQUARE|he is going up|already sitting on the flat hand; the ground drops away and he grabs a finger|roofs sinking, his loose sleeve swinging|light turns gold as he clears the shade|slow breath|R30, R10|HARD
really gently,|C|level with him on the hand|Boy in the suit / on the hand|he peeks over the edge and his shoulders drop|he peeks over the edge, face showing; his shoulders drop and he half smiles|warm breath ruffles the fur, birds below him|gold|slow breath|R07|
and patted my head.|F|3/4 front, high|Boy in the suit, one giant finger / on the hand|a finger the size of him, patting|the finger pats twice; on the second pat the head slips over his eyes, the only time it does|birds going by|gold, pink sky|two soft pats|R10|HARD
It had seen the suit|W|behind its ear, pushing in slowly|Real monster / HILL, night|the monster watching the town's screen from the dark|its big ear and cheek frame the left; it leans in to the tiny glowing screen|ear flicks, screen flicker on its fur|night blue, purple edge light|crickets, tinny telly|R23, R14|HARD
on the news.|I|its view, ear tuft and one paw at the frame edge|big screen with the suit on it, the monster's paw / SQUARE, night|FRIDAY NEWS: MONSTER!|the suit stomps on the screen; the giant paw reaches in and strokes it once|ticker sliding|screen glow, dark round it|tinny brass|R42|
It thought I was its baby.|F|above the hands, its face filling the top|Boy in the suit, real monster / cupped hands, day|a giant rocking him like a baby in a cradle|he lies in its two cupped hands, hood back, face up; the hands rock left and right; its lids go soft|fur ruffling, his loose feet sticking up|gold and pink, two purples|a hum like a lullaby|R21, R06|HARD
And every Friday,|W|behind its ears, much wider and higher than s35|Real monster, square far below / HILL, day|it was there every week|ears and shoulders dark in front, tiny show in the bright square; its paw waves at the little purple one|grass, cloud shadow|dark near, bright far|far crowd|R23, R14|
it had watched Captain|C|level with one eye|Real monster / HILL, day|a tiny yellow figure in its eye|the pupil follows the yellow dot, the lid lowers|grass blades in front|day, eye bright||R46|
Bolt punch me.|F|high, its view, two giant paws gripping the ridge at the bottom of the frame|Bolt, suit, the monster's paws / SQUARE from the HILL|Bolt punching the little purple one while the paws clench|white burst, the suit is already flying back; the paws crush the ridge|coins, earth crumbling|the same bright day, dark paws|three far thuds|R29, R23|HARD
It turned and|C|high, front, close|Real monster, boy sitting in its raised hand at the frame edge / SQUARE|its face changing|soft eyes; the brow drops at 0.4 and the pupils narrow|boy grips the thumb, hood back|gold goes to blue shade|low growl|R46|HARD
looked at Uncle|W|over its cheek, down, Ray a quarter of the frame high|Real monster's cheek and brow, Bolt / SQUARE|small yellow Ray, alone in its shadow|the shadow slides over Ray; he is still waving|cape settling|he stands in the last bright patch and it shrinks|sound drops out|R23, R32|HARD
Ray.|C|3.9, front|Bolt / SQUARE|Ray's smile falling off|big grin holds, eyes climb, then the jaw drops and the pupils shrink to dots|hot breath blows his mask up|purple shade over a yellow collar|one small gulp|R20, R07|
He's still running.|W|2.6, long road, side-on, the opposite way from s19|Ray / HILL road, next morning|Ray still going, throwing his costume off|sprints right to left and flings his mask away; the cape and one boot already lie on the road behind him|dust, hedges, ground shaking|clean morning|fast steps|R01, R46|
Now it comes every Friday,|W|3.2, from the seats, tilting down from the bent clock|Real monster, crowd / SQUARE|the monster sitting politely under the clock it bent|starts on the bent clock, held up with one giant plaster, then the monster sitting between the houses; people wave|flags, balloons|clean morning, cream|soft thump, cheer|R42|crowd
just to check on me.|M|3.4, inside, past the boy|Boy, giant eye / LIVING ROOM window|a giant eye at his window|boy at his breakfast looks up, holds up his homework; the whole eye dips twice, yes|curtains sucked in and out by breath|warm, purple window|sniff|R46, R40|
And nobody wants|F|3.0, front of a table|Three townsmen, table / SQUARE|HERO WANTED, and no one stepping up|three men in a line in front of the sign; each steps back in turn; a huge shadow crosses them|sign swinging, papers blowing off|clean morning, then shade|one step, another, another|R31|
to be Captain Bolt.|I|4.0, level with the hooks, window between them|the torn cape, mask and one boot, the suit / LIVING ROOM, by the door|Ray's thrown-off costume hanging beside the monster suit|the torn cape hangs still beside the suit; the giant eye rises into the window, narrows at it, and one huff of breath blows the costume off its hook|purple sleeve swings, curtains blow|warm beam, yellow and purple|hook creak, huff, soft thud|R08, R46|HARD""".split("\n")
head='''# My Dad Is The Monster: shot plan

## The four lines
1. **New look by 5 seconds:** dark teal garage (s1-s3), then the full bright square (s4, at 4.8 s).
2. **It leaves a mark:** the clock bent in s18 opens s40 as its must-see, still bent, with a giant plaster on it. The costume Ray throws off in s39 is the one hanging in s43.
3. **Person and threat in one shot, then a big reaction:** s26 (nose to nose), where he jolts back off his feet; s37 (Ray in its shadow), then s38 (his smile falls off, close).
4. **The past is acted out:** the Friday shows in s4-s8, and again from the monster's side in s30-s31 and s33-s35.

**The boy in the suit (s22-s37):** the head sits back like a hood and his whole face shows; it covers his eyes once, as the joke in s29. Costume parts are rigid: only sleeve ends and tail swing, as separate pieces.
**The giant's face:** lids, brow, pupils and jaw are separate moving parts, proved on stills before s25 is staged.
**Direction:** Ray runs left to right toward the giant (s19-s20) and right to left away from it (s39).

**Flashbacks:** every one keeps its ear, paw or cheek in the frame, so the viewer knows it is remembering.

## Clues
| planted | what you think then | paid |
|---|---|---|
| two round eyes on the ridge behind the show (s5) | background | s30, s33: it was watching all along |
| the suit's button eye (s2, s14) | a cheap costume | s25: the real one has wet, moving eyes |
| Bolt always wins, chart BOLT 41, MONSTER 0 (s10) | a joke | s35-s38: it saw every punch |
| the suit on its hook (s14) | no monster today | s43: Bolt's costume hangs there now, for a moment |

## Three ways to end it
Safe: the monster waves goodbye. Ambitious: the whole town as monsters. **Chosen, the unexpected one:** the eye at the window blows the empty hero costume off its hook.

## The table
Sizes: W wide, F full, M waist, I insert, C close. Lens = height in studs. Rows live in `studio/mkplan.py`.

'''
o=io.open("projects/monster-dad/shots.md","w",encoding="utf-8"); o.write(head+"| "+" | ".join(H)+" |\n"+"|---"*len(H)+"|\n")
for i,r in enumerate(R,1):
    c=[x.strip() for x in r.split("|")]; assert len(c)==11,(i,len(c),c)
    o.write("| "+" | ".join([f"s{i}",c[0],"-",*c[1:4],c[4],*c[5:]])+" |\n")
o.close(); print(len(R),"rows")
