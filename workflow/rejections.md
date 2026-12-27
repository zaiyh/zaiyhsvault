# Rejections, newest first

Format and causes: `learning.md`. Everything before V2 is in `archive/v1/lab/lessons.md`; its live lessons are in `mistakes.md`.

## 2026-12-27, Class Photo, first clip version five (shots 1-8)
**zaiyh:** "the only issue I have with these is the characters are they're even too animated. Like, why does he look like he's flying when he's moving his arms? Same with the teacher. [...] his walk looked horrible. I don't understand. We have built-in animations for this stuff. What are we doing?"
**Wrong:** arms swing out sideways like wings (boy s1-s3, s5; Miss Hale s4), too much moves at once, and the walk is a waddle.
**Cause:** 4 bad judgement, and 6 wrong check. Walks and arm moves were hand-made in code instead of using ready animations, then made bigger to raise the movement number.
**Change:** walks use Roblox's own R6 walk (animation 180426354) led by the distance walked; the body faces what the hand touches, so the arm goes forward and never out sideways; bobbing and swaying removed; one small action per shot. The animation skill now says so.
**Tested:** version six, eight frames in a row per shot: no sideways arms, ordinary steps. zaiyh has not judged it yet.
