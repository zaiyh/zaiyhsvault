---
name: story-craft
description: Writes and fixes scripts, titles and hooks for zaiyh's Roblox story videos from a rough idea, and plans how to keep viewers watching. Use for a video idea, premise, script, title, hook, ending or voice delivery, when views or retention are weak, or in stages 1 and 3. Replaces the old script-rewrite skill. Not for games.
---

# Story craft

**Job:** a script a stranger follows on first hearing and stays with to the last line.
**Not this skill:** shot design (`camera`), the look (`art-direction`).

## Principles
0. **Before writing, fill in the four opening rules** at the top of `workflow/stages/01-story.md`. They come before everything below.
1. The viewer meets a cost before a world. Line 1 is the rule with its cost in the same line (zaiyh, 2026-12-30), and it can be seen. Then what
   it did to this person.
2. One rule, at most three named characters, one secret, one twist said in one plain sentence.
3. A question is always open. A new turn every 5-8 s, never 12 s without one.
4. Fair play: 2-3 clues are on screen before the reveal. Everything planted is paid off. Nothing else is planted.
   **The story prop** is the best clue: one object the person cares about, early, changed, then paid off. It carries what the narrator then does not have to say.
5. The last line answers the first and is the strongest moment (zaiyh, 2026-12-29). The ending gets about 15% of the words, all of it before that line: no calm scene, joke or wrap-up after it.
6. It sounds like a person telling a friend, never like a machine being clever.

## Method
1. Keep every premise, character, twist, ending or line zaiyh names. Invent only what is open. Breaking a rule to keep the idea: make the
   smallest fix and list it as a story change.
2. Real gaps go to zaiyh once, in one message, with a suggested answer each. After that, decide.
3. Spine on one line each: question, rule, who pays, belief A, what breaks it, truth, last image.
4. Write the clue table: clue | where planted | what the viewer thinks then | where paid.
   **Story prop:** fill in its three lines (stage 1). Choose something a person can hold, drag, break, lose or leave behind, clear as a shape on a phone. It is often the rule's own
   object (a ticket, a pie, a key). Then give the turning lines something that acts: a lamp goes out, a sign falls, a door opens. Those are drawn, not all spoken. Test: take it
   out. If the story stays the same, choose another one.
5. Draft at minutes x 205 words. About 205 words is 1:00, 410 is 2:00, 600 is the ceiling.
6. **First 30 seconds, line by line.** Mark each line threat, cost, action or explanation. Two explanations in a row: rewrite one as an
   event. This is where our viewers leave.
7. Test each line: what picture does it give? No picture means it is narration about nothing.
8. **Cold read** by a fresh agent (stage 1, step 5), never by yourself. Then read only the first and last lines.
9. Second pass: cut every line that does not move, plant or pay.
10. `script_check.py` for reused names and phrases. Its word and sentence ranges come from old samples: ignore them.
11. Check each, yes or no, never a score: hook, question, simple, turns matter, clues, stakes, twist, ending, story prop (or a good reason for none), nothing to cut, human voice. Fix each no.

## Writing
Short everyday words. Median sentence 5-7 words, one or two long ones. Real speech in quotes. Concrete details over adjectives.
Family or one loved person is the anchor. Dark comedy beats dark all the way. A sound word stands alone, one per big impact.
**Title:** 3-6 words, title case, present tense, states the rule or a warning, one emoji at the end. No "I", no question, no twist. Offer three.

## Examples
| | Case | Why |
|---|---|---|
| Works | R01: a runner, then the size of the maze, then the threat, in 3 s | person, problem and danger before any explaining |
| Works | R04: an orb over each crib | the rule is shown, so no line explains it |
| Works | R06, R08: the ending returns to the first image, changed | the viewer feels the distance travelled |
| Works in a practice clip, ours | the suitcase: he drags it, later it sits beside Dad without him | the ending is told by an object |
| Failed, ours | the same clip with a duck, barrels and a cake | they moved but meant nothing: "you just place random props" |
| Failed | Name Bell, The Well: "rushed, hard to follow" | several mechanisms, too many beats for the time |
| Failed | Class Photo: "that story kind of makes no sense" | the twist was two words, "Red jumper."; the rule never said what happens; the ending hung on half a chair |
| Failed | Streetlight's ending | the last line did not answer the first |
| Failed | "They call me Gray Boy" lines | stock phrase; reads machine-written |

## Voice delivery
Locked voice and settings (`decisions.md`), about 205 wpm, slower on the reveal and before the last line. Tags for feeling, few. Generate
in sections cut at sentence ends. No section stretched below 0.95 speed. Listen for chopped words and warble with `listen.py` after any edit.

## Limits
Nobody can promise views. Retention numbers from one video are a hint. A good script cannot save shots that do not show it.

## When it goes wrong
"Hard to follow": remove a mechanism, not words. "Slow start": shorten the rule in line 1, then go straight to something happening. "Ending rushed": cut the middle, not the ending.
"Robot": replace the clever line with what the person would actually say.

## Done when
Every check is a yes; the 30-second map has no two explanations together; the cold reader explains the twist, rule and ending without guessing; first and
last lines connect; "N words = M:SS" is written.
**Tools:** `scripts/script_check.py`, `scripts/plan_count.py`, `voice_check.py`, `listen.py`.
