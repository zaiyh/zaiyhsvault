# Eyes Down: cast (stage 4, 2026-12-19)

Built by `studio/cast.luau` into ServerStorage.ED_Cast: real catalog items worn as Studio wears them, on Light's
approved slim R6 body (BR_Cast.MC), anime face accessory, 3D sneakers on everyone. Body skin = the face texture's own
skin (sampled), so arms match faces. Picked by eye from `assets/roblox/clothing/eyes-down/*.jpg`.

| Who | Look | Face |
|---|---|---|
| Eli (12, narrator) | short swept brown hair, red hoodie, jeans, black backpack | 18498700816, irises recoloured red -> brown (`studio/eli_iris.py`) |
| Nate (best friend) | curly black hair, round glasses, red/green striped sweater, khakis | Cute Freckle Face 14226193665 (big eyes for the scared beats) |
| Mrs. Kemp (teacher) | brown bun, white cardigan, black pants | 17813805445 |
| Mom | brown low pigtails, pink blouse, light jeans | Anime Face Girl 11118612057 |
| Lunch lady | bun + hairnet, overall apron | 14017352049, fanged grin erased (she only ever shows worried) |
| Orange man | cap, red flannel, jeans | 75552351768422 |
| Crossing guard | cap, hi-vis vest | 78765321097866 |
| S1-S10 | the class / cafeteria, mixed hair, shirts, faces | catalog faces, neutral |
| A1-A4 | townsfolk walking eyes-down; A4 = the teacher who goes quiet | catalog faces, neutral |

Rejected on the lineup: Eli's two first hairs hid his eyes; Mom's first hair was a top bun only; three girls' shirts were
crop tops; Nate's first face was one eye on a mesh (no face to paint emotions on); the hair under the caps swallowed them;
three PUFFALY faces say "do not use my art", so they are never edited.

## Acting faces (`assets/roblox/talkfaces/eyesdown/ids.json`, 39 uploaded)
Made with `cast_emotions.py` (mouths; new `y0,y1` band and `dark` options for a big grin / a blush), `eye_emotions.py`
(lids: sad2, worried2, shocked2) and `talk_faces.py` (closed / mid / wide).
- Eli: neutral, worried2, sad2, shocked2, worried_talk (his two questions).
- Nate: happy + happy_talk (cow joke), worried2 + worried_talk (the scared lines), sad2, shocked2.
- Kemp: neutral + talk (lesson), happy + happy_talk ("Let's try that again"), shocked (mouth only: her shocked2 lids looked pasted on).
- Mom: happy + happy_talk (day 41), sad2 + sad_talk (red-eyed last morning), worried2.
- Lunch lady: worried2 + worried_talk ("Eyes down, sugar.").
Swap per frame: the face accessory Handle is a MeshPart, so set `Handle.TextureID` (tested on all five 2026-12-19).
