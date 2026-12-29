Reviewed: out/monster-dad/v8send/Monster Dad take 8 - phone copy.mp4

VERDICT: FAIL' not in l or 'SCORE: 60' not in l: continue
      def walk(o):
          global hit
          if isinstance(o,str):
              if 'VERDICT: FAIL' in o and 'SCORE: 60' in o and 'Major] 40-144' in o and (hit is None or len(o)<len(hit)): hit=o
          elif isinstance(o,dict): [walk(v) for v in o.values()]
          elif isinstance(o,list): [walk(v) for v in o]
      walk(json.loads(l))
i=hit.index('VERDICT: FAIL'); hit=hit[i:]; hit='\n'.join(x[2:] if x.startswith('  ') else x for x in hit.split('\n')); open(W+'/take8.txt','w',encoding='utf8').write(hit); print(len(hit), hit[:80], '...', hit[-120:])
E
$P scripts/review_record.py projects/monster-dad $W/take8.txt "out/monster-dad/v8send/Monster Dad take 8 - phone copy.mp4" 2>&1 | tail -3
cat > $W/notes.py <<'E'
import subprocess,sys
W=sys.argv[1]; g=lambda p: subprocess.run(['git','show','origin/main:'+p],capture_output=True).stdout.decode('utf8')
t=g('workflow/rejections.md'); k='## 2026-12-28, My Dad Is The Monster, takes seven and eight'; assert t.count(k)==1
n='''## 2026-12-28, My Dad Is The Monster, take eight (clock, crowd, whole map)
**zaiyh:** "making that clock a better model. The clock model's kind of trash." / "in the crowd of people throwing money at Captain Bolt, you have two of the same exact people in front of each other." / "look at mostly every speck of this map [...] look at our references, because it's obvious if you actually analyze our references, our past videos that passed, and then what you have now to see what you can fix."
**Wrong:** the clock was plain bars on a white disc; 8 people were each used twice for a crowd of 16; the town was evenly lit with pale flat paving, near-white houses, a bare green dome for a hill and bunting across heads.
**Cause:** 4 bad judgement, 6 wrong check. Detail was added and counted, but our town was never laid beside Old Souls' day frames and Memory Shop in one picture. Nothing checks for the same person twice.
**Change:** modelled clock and slate roof (`town_kit.py`); 16 different people; herringbone paving with dark joints; harder sun and deeper shade; wooded hill; white walls toned down; bunting out; the gold statue (it read as a second hero) moved off the hero's shot.
**Tested:** stills of every town shot. Near-black by day 2.3% to 5.5% (Old Souls about 8-14%), near-white 2.5% to 1.2%. Not judged by zaiyh yet.

'''
open(W+'/rejections.md','w',encoding='utf8',newline='\n').write(t.replace(k,n+k))
s=g('projects/monster-dad/state.md').rstrip('\n')+'''
- 2026-12-28 night: takes 7 and 8 sent on zaiyh's word, both NOT PASSED. Take 8 reviewed: 70 weighted, lowest part 60, FAIL. zaiyh then asked for a better clock, no repeated people and a study of the whole map against the references and our approved videos.
- Done since, checked on stills: clock and roof models (`town_clock`, `town_spire`: push with `library/mesh/push_props.py monster-dad TownKit ...` after reopening Studio, then rebuild square, hill, city in that order), 16 people, paving, light, hill, white walls. s1-s3: the head goes up over the boy's own head and s3 is filmed from the other side. s9: Ray side-on to the sandwich. s10: money pressed onto the table. s6 and s8 cameras slower.
- Night windows and the monster facing the TV (s29) are done on stills, not recorded. zaiyh picks between take five's intro and the newer one.
- A change to a few shots only: `out/monster-dad/part.sh <new> <base> "from-to ..."` runs every check and records just those frames.
'''
open('projects/monster-dad/state.md','w',encoding='utf8',newline='\n').write(s)
E
$P $W/notes.py $W
export GIT_INDEX_FILE=$W/md.index; git read-tree origin/main
git add -- projects/monster-dad/studio/{cast,city,garage2,mood,opening,show4,square}.luau projects/monster-dad/state.md projects/monster-dad/reviews scripts/blender/props/town_kit.py scripts/blender/props/town_clock.py scripts/blender/props/town_spire.py library/props/town_clock library/props/town_spire
git update-index --cacheinfo 100644,$(git hash-object -w $W/rejections.md),workflow/rejections.md
git diff --cached --stat origin/main | tail -20
T=$(git write-tree); C=$(printf 'Monster Dad: new clock and roof, 16 different people, harder light and real paving; head pull, sandwich and money restaged; take eight review filed\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\n' | git commit-tree $T -p origin/main); unset GIT_INDEX_FILE; git push -q origin $C:refs/heads/main && git fetch -q origin main && git log --oneline -1 origin/main
