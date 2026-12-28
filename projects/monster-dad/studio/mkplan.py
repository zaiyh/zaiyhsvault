"""Rebuilds ../shots.md. Edit rows here, run from the vault root, then scripts/plan_count.py --write."""
import io
H="shot | words | s | size | lens | who / set | must be seen | who does what (notice, act, react) | also moving | light and colour | sound | reference | hard?".split(" | ")
R="""I pulled the monster's head off,|F|2.6, front, rolled 15 degrees, level by frame 6|Boy, suit / GARAGE|the monster head coming off|Boy on a crate behind, arms through the head, heaves it up and staggers back with it|steam puffs from the neck, lamp swings|teal dark, lamp right behind the head|soft pop of cloth, squeak|R29, R01|HARD
and my dad was inside.|M|3.4, front|Dad, boy behind / GARAGE|Dad's sweaty face on the monster's body|Dad blinks, sees the boy, freezes with his big paws up|steam, hair springing up|warm lamp on his face||R16|
"Don't tell Mum," he said.|C|4.0, 3/4 left|Dad / GARAGE|Dad's guilty face|leans right into the lens, eyes slide to the house door and back|lamp swinging, shadow sliding|same, closer|distant door|R09|
Every Friday, a monster|W|3.0, low across the seats|Suit, crowd / SQUARE|the monster stomping past the town hall|suit stomps in on wide steps, kicks a fruit cart over|oranges rolling, flags, people jumping up|full bright day after the dark garage|stomps, crowd gasp|R31|
attacks our city.|F|2.4, front, left of centre|Suit, crowd / SQUARE|the suit roaring, two round eyes on the hill far behind|suit rears up and roars; three people run past the lens; behind the ridge two eyes blink once|capes on the stand flapping|bright|roar, squeals|R01|crowd
Captain Bolt punches it,|F|2.8, side-on|Bolt, suit / SQUARE|the punch|Bolt lands from a step, winds up; white burst; the suit is already flying back, one foot in the air|burst rays, cape whip|white burst, yellow against purple|thud|R29|HARD
and everybody pays him.|W|5.5, looking down|Bolt, crowd / SQUARE|money raining on Bolt|Bolt turns on the spot with his arms wide; crowd throws coins and notes|notes fluttering, coins bouncing|bright, gold glints|cheer, coins|R31|crowd
But Captain Bolt|C|3.9, just under, front|Bolt / SQUARE|the hero's mask and big chin|chin up, turns to his good side, one tooth glints|cape edge in the wind|sun behind his head||R28|
is my Uncle Ray,|M|3.4, front|Ray, mask up on his forehead / GARAGE|the same chin eating a sandwich|mask shoved up, mid-bite, sees us, stops chewing|lamp swinging, crumbs|back to the teal garage|bite|R40|
and the monster is Dad in a suit.|W|3.2, from the door|Dad, Ray, boy / GARAGE|headless suit counting money beside Ray|Dad in the suit deals notes in two piles; boy in the doorway folds his arms; both men look up|chart WHO WINS on the wall, lamp|teal with one warm pool|notes|R28|
Then Dad broke|F|2.6, side|Dad in the suit / GARAGE|his foot on the skateboard|walks backwards bowing, steps on the skateboard, arms start to wheel|board shooting off, a mug tipping|same|wheels|R43|fall
his leg.|I|1.6, at the cast, Dad's face behind it|Dad, boy / LIVING ROOM|the big white cast|the cast drops onto a cushion toward the lens; behind it Dad winces, the boy writes OOPS on it|cushion squashes, crisps jump|honey warm|thump|R30|
So this Friday,|W|3.4, from the kitchen side|Dad, boy / LIVING ROOM|a lazy day at home|both slump on the sofa in time, share the crisps, telly flickering; calendar shows FRIDAY ringed|telly light, curtain|honey warm|telly murmur|R15|
there was no monster.|I|4.2, level with the hook|Suit / LIVING ROOM, by the door|the empty suit on its hook|the suit sags and turns slowly on its hook; the boy throws a crisp at it|one arm swinging|a window beam on the purple||R08|
Boom.|F|2.4, rolled 12 degrees|Dad, boy / LIVING ROOM|both thrown up off the sofa|both leave the sofa, crisps in the air, heads snap to the window|dust, pictures tilt, lamp falls|light dips to blue|deep boom|R43|
Outside,|M|3.3, from outside the glass|Boy, Dad behind on one leg / LIVING ROOM window|his face at the window going white|boy slaps both arms on the glass, mouth opens; Dad hops up behind him|purple reflection climbs across the glass|blue shade falling over him|glass rattle|R07|
a monster was climbing|W|3.0, low, looking up|Real monster / SQUARE|a giant monster on the town hall|hauls itself up the tower, arm over arm, tail knocking flags|bricks falling, pigeons bursting out|storm-blue shade, bright sky behind it|stone cracks, wings|R46, R01|HARD
the town hall.|I|clock height, drone side|Real monster's hand, clock / SQUARE|the clock bending in its hand|the giant hand closes on the clock and it folds; the hands spin|sparks, glass|purple against cream|metal groan|R29|
And Uncle Ray was running|W|2.4, behind Ray, then he passes the lens|Bolt, real monster / SQUARE|tiny grinning hero, giant monster|Ray checks his hair in a shop window, grins, and sprints away from us into the shade, over-long cape dragging|crowd streaming toward the lens, papers|he is the only yellow, in the bright pool|running steps|R23|HARD
straight at it, waving.|F|2.6, front, tracking back|Bolt / SQUARE|Ray waving like it's a friend|runs at the lens, waves both arms over his head, points at his watch|cape, bricks landing behind him|shade edge crossing him|"oi" from far off, low|R46|
He thought it was Dad.|M|3.4, inside, behind and beside Dad, the square seen through the glass|Dad, boy, tiny Ray far outside / LIVING ROOM window|Dad is right here, while Ray winks up at the wrong monster outside|Dad on one leg shakes his head hard and bangs both paws on the glass; outside tiny Ray gives a thumbs-up to the giant; boy looks at Dad, then at the hook|curtain, shaking lamp|warm inside, blue outside|knocking on glass|R07|
So I put on Dad's suit,|F|2.8, front|Boy, suit / LIVING ROOM|the head dropping over him|boy jumps in the legs, tugs; the head falls from the hook and swallows him to the chest|sleeves flopping, hook swinging|beam on purple|cloth, thump|R39|HARD
ran out there,|W|3.0, low in the square|Boy in the suit / SQUARE|a small floppy monster running|bursts through the door, trips on a sleeve, keeps going; folds of suit drag behind|door swinging, crowd parting|out of warm into blue shade|flapping feet|R47|
and roared.|M|2.4, looking up at him|Boy in the suit / SQUARE|his face inside the monster's mouth|plants his feet, arms up, throws his head back; his own face shows in the mouth|fur shaking, leaves|rim light from behind|small squeaky roar|R31|
The real monster|C|high, level with its face|Real monster / SQUARE|the giant face turning|stops chewing the clock, the head comes round, eyes find him|breath cloud, ear twitch|storm blue, wet eyes bright|low breath|R46|HARD
stopped.|W|3.0, side-on|Boy in the suit, real monster / SQUARE|same shape, tiny and giant, nose to nose|nobody moves but the monster, bending down until its nose is over him; he leans back|one brick rolls to a stop, flags drop|a gap of light between the two|sound drops out|R23, R32|HARD
Then it picked me up,|F|rising with the hand|Boy in the suit, giant hand / SQUARE|he is going up|the flat hand slides under and he sits down hard; the ground drops away|roofs sinking, his loose sleeve swinging|light turns gold as he clears the shade|slow breath|R30, R10|HARD
really gently,|C|level with him on the hand|Boy in the suit / on the hand|his scared eyes in the suit's mouth|peeks out with one eye, then the other|warm breath ruffles the fur|gold||R07|
and patted my head.|F|3/4 front, high|Boy in the suit, one giant finger / on the hand|a finger the size of him, patting|the finger pats twice, he bobs down each time, the head slips over his eyes|fur puffing up, birds going by|gold, pink sky|two soft pats|R10|HARD
It had seen the suit|W|behind the ridge|Real monster / HILL, night|the monster watching the town's screen from the dark|lies on its belly behind the hill, chin on its paws, tail wagging|trees swaying, screen flicker on its fur|night blue, purple edge light|crickets, tinny telly|R23, R15|
on the news.|I|level with the screen|big screen, suit on it / SQUARE, night|FRIDAY NEWS: MONSTER!|the suit stomps on the screen; the monster's round eyes reflect over the picture|ticker sliding|screen glow|tinny brass|R42|
It thought I was its baby.|F|high, wide enough for both heads|Boy in the suit, real monster / against its cheek|the same face big and small, side by side|its eyes go soft and wet, then it presses him to its cheek; his arms stick out and he gives us a stiff look|fur squashing, ear drops, heartbeat bob|gold and pink, two purples|heartbeat, purr|R21, R06|HARD
And every Friday,|W|behind the monster's ears|Real monster, square far below / HILL, day|it was there every week|its ears and shoulders dark in front, tiny show in the bright square; it claps, then stops|grass, cloud shadow|dark near, bright far|far crowd|R23|
it had watched Captain|C|level with one eye|Real monster / HILL, day|a tiny yellow figure in its eye|the pupil follows the yellow dot, the lid lowers|grass blades in front|day, eye bright||R46|
Bolt punch me.|F|high and far, like its view|Bolt, suit / SQUARE|Bolt punching the little purple one|wind-up, burst, the suit cartwheels; Bolt bows|coins, hats|the same bright day|three far thuds|R29|HARD
It turned and|C|high, front|Real monster / SQUARE|its face changing|soft look drops, brow comes down, the head swings past the lens|boy on its shoulder slides and grabs fur|gold goes to blue shade|low growl|R46|
looked at Uncle Ray.|W|over its shoulder, down|Real monster, boy, Bolt / SQUARE|small yellow Ray, alone in its shadow|Ray stops mid-wave, arm still up, looks at the zipless back of the monster, his smile goes|cape settling, the crowd backs out of frame|he stands in the last bright patch and it shrinks|sound drops out|R23, R32|HARD
He's still running.|W|2.6, long road, side tracking|Ray / HILL road, next morning|Ray still going, costume in rags|sprints past in half a cape and one boot, past a sign NEXT TOWN 40; ground shakes and he goes faster|dust, hedges|clean morning|fast steps|R01|
Now it comes every Friday,|W|3.2, from the seats|Real monster, crowd, Mum / SQUARE|the monster sitting politely in the square|folds itself down between the houses, tail round the fountain; people wave, Mum folds her arms; the bent clock is still bent|flags, balloons|clean morning, cream|soft thump, cheer|R42|crowd
just to check on me.|M|3.4, inside, past the boy|Boy, giant eye / LIVING ROOM window|a giant eye at his window|boy at his breakfast looks up, holds up his homework; the eye reads it and nods|curtains sucked in and out by breath|warm, purple window|sniff|R46, R40|
And nobody wants|F|3.0, front of a table|Three townsmen, table / SQUARE|HERO WANTED, and no one stepping up|three men in a line in front of the sign; each steps back in turn; a huge shadow crosses them|sign swinging, papers blowing off|clean morning, then shade|one step, another, another|R31|
to be Captain Bolt.|I|4.0, level with the hooks|Bolt costume, suit / LIVING ROOM, by the door|the empty hero costume beside the monster suit|the yellow costume turns on its hook until the bolt faces us; behind it in the window the giant eye blinks|purple sleeve swings and pats it|warm beam, yellow and purple|hook creak, music holds|R08|HARD""".split("\n")
head='''# My Dad Is The Monster: shot plan

## The four lines
1. **New look by 5 seconds:** dark teal garage (s1-s3), then the full bright square (s4).
2. **It leaves a mark:** the town clock the monster bends in s18 is still bent in s39. Ray's costume is rags in s38 and hangs empty in s42.
3. **Person and threat in one shot, then a big reaction:** s19 (Ray runs at the giant), s26 (boy and giant nose to nose), then s28; s37, then s38.
4. **The past is acted out:** the Friday shows happen on screen in s4-s8, and again from the monster's side in s30-s31 and s33-s35.

## Clues
| planted | what you think then | paid |
|---|---|---|
| two round eyes on the hill behind the show (s5) | background | s30, s33: it was watching all along |
| the suit has a zip and a button eye (s2, s14) | a cheap costume | s25: the real one has wet eyes and no zip |
| Bolt always wins, chart BOLT 41, MONSTER 0 (s10) | a joke | s35-s37: forty-one punches it wants to talk about |
| the suit on its hook (s14) | no monster today | s42: Bolt's costume hangs there now |

## Three ways to end it
Safe: the monster waves goodbye. Ambitious: the whole town as monsters. **Chosen, the unexpected one:** the empty hero costume, with the giant eye still at the window.

## The table
Sizes: W wide, F full, M waist, I insert, C close. Lens = height in studs. Rows live in `studio/mkplan.py`.

'''
o=io.open("projects/monster-dad/shots.md","w",encoding="utf-8"); o.write(head+"| "+" | ".join(H)+" |\n"+"|---"*len(H)+"|\n")
for i,r in enumerate(R,1):
    c=[x.strip() for x in r.split("|")]; assert len(c)==11,(i,len(c),c)
    o.write("| "+" | ".join([f"s{i}",c[0],"-",*c[1:4],c[4],*c[5:]])+" |\n")
o.close(); print(len(R),"rows")
