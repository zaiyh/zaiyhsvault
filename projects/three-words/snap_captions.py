"""A caption that starts one frame before a cut shows the next word on the old picture: move it to the cut. Run after make_captions.py.
Frames before 376 are zaiyh's approved clip and stay as they were (approved_check compares them)."""
import json, os
D = os.path.dirname(os.path.abspath(__file__)); cuts = {int(l.split()[1]) for l in open(D + '/cuts.txt') if l.strip()}
for p in ('blender_final.json', 'captions.json'):
    d = json.load(open(f'{D}/{p}', encoding='utf-8')); n = 0
    for w in (d['captions'] if isinstance(d, dict) else d):
        if w['f'] >= 376 and w['f'] + 1 in cuts: w['f'] += 1; n += 1
    json.dump(d, open(f'{D}/{p}', 'w', encoding='utf-8', newline='\n'), ensure_ascii=False, indent=0); print(p, n, 'moved to the cut')
