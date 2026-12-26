"""Applies the proposed V2 changes to a COPY of scripts/hooks (argv[1] = folder that holds scripts/hooks)."""
import sys
d = sys.argv[1] + '/scripts/hooks/'
W = 'workflow/stages/'


def sub(f, prs):
    t = open(d + f, encoding='utf-8', newline='').read(); crlf = '\r\n' in t; t = t.replace('\r\n', '\n')
    for a, b, n in prs:
        assert t.count(a) == n, (f, a, t.count(a)); t = t.replace(a, b)
    open(d + f, 'w', encoding='utf-8', newline='').write(t.replace('\n', '\r\n') if crlf else t)


sub('session_brief.py', [
    ("MASTER-PROMPT section to re-read now.", "workflow stage to re-read now.", 1),
    ("MASTER-PROMPT section to read before doing it", "stage file to read before doing it", 1),
    ('"lab/stages/1-story-script.md + 5-shot-plan.md"', f'"{W}01-story.md + {W}03-preproduction.md"', 1),
    ('"lab/stages/1-story-script.md"', f'"{W}01-story.md"', 1),
    ('"lab/stages/2-voice.md"', f'"{W}03-preproduction.md"', 1),
    ('"tune_check + look_check PASS (ticked by the checks themselves, from checks.json)", "lab/stages/3-sets-look.md + 4-cast-animation.md"',
     f'"every set and the cast passed their look samples; look_check PASS (ticked by the check itself)", "{W}04-environment.md + {W}05-characters.md"', 1),
    ('"lab/stages/5-shot-plan.md"', f'"{W}03-preproduction.md"', 2),
    ('"lab/stages/6-v1-first-scene.md"', f'"{W}06-shots.md"', 3),
    ('"storyboard + shot list sent to zaiyh", "lab/stages/7-checks-v2.md"', f'"storyboard + shot list sent to zaiyh", "{W}06-shots.md"', 1),
    ('he answers only if something is wrong", "lab/stages/7-checks-v2.md"', f'he answers only if something is wrong", "{W}06-shots.md"', 1),
    ('"lab/stages/7-checks-v2.md"', f'"{W}07-artistic-review.md"', 3),
    ('"lab/stages/8-final-v3.md"', f'"{W}10-final.md"', 2),
    ("the rows of lab/recurring-mistakes.md for", "the rows of workflow/mistakes.md for", 1),
    ('nums = set(re.findall(r"(\\d)-[a-z]", sec))', 'nums = {str(int(n)) for n in re.findall(r"stages/(\\d\\d)-", sec)}', 1),
    ('os.path.join(root, "lab", "recurring-mistakes.md"), encoding="utf-8") if re.match(r"\\| \\d \\|", l)',
     'os.path.join(root, "workflow", "mistakes.md"), encoding="utf-8") if re.match(r"\\| M\\d+ \\|", l)', 1),
    ('return [f"  - {r[1]} ({r[2]}). Do: {r[3]}. Caught by: {r[4]}" for r in rows if r[0] in nums]',
     'return [f"  - {r[0]} {r[2]}. Do: {r[3]}" for r in rows if r[1] in nums]', 1),
    ('then read lab/MASTER-PROMPT.md and lab/stages/0-start.md.', f'then read workflow/MASTER.md and {W}00-session.md.', 1),
    ('lab/MASTER-PROMPT.md + lab/stages/ are the rules.',
     'workflow/MASTER.md + workflow/stages/ are the rules, with the skills in .claude/skills. Nothing in archive/ is a rule.', 1),
    ('["tune_check", "look_check"], root', '["look_check"], root', 1),
    ('read lab/MASTER-PROMPT.md (the map) and {nxt[1]}, ', 'read workflow/MASTER.md, projects/{video}/state.md and {nxt[1]}, ', 1),
    ('and post its checklist to zaiyh. Before sending anything: lab/stages/send-check.md. ',
     'and post its exit list to zaiyh. Before sending anything: workflow/send.md. ', 1),
    ("HOW TO WORK: MASTER-PROMPT section 1 (zaiyh's directive, the main workflow): he should never",
     "HOW TO WORK: the loop in workflow/MASTER.md: aim, retrieve the skill and 2-4 references, hardest first, look blind, fix the cause. zaiyh should never", 1),
    ('Update notes.md, Vault/Videos.md, lab/lessons.md.', f'Do {W}11-learning.md, then update Vault/Videos.md.', 1),
    ('Budget (MASTER-PROMPT 7)', 'Budget', 1),
    ("yes opened (MASTER-PROMPT 3)", "yes opened", 1),
    ('Rejections go in lab/lessons.md at the top IMMEDIATELY, before the fix: what I did, what zaiyh wanted, the rule, the check that catches it.',
     'Rejections go in workflow/rejections.md at the top IMMEDIATELY, before the fix, by the method in workflow/learning.md.', 1),
    ('os.makedirs(os.path.join(d, "lab")); open(os.path.join(d, "lab", "recurring-mistakes.md"), "w").write("| 3 | Grain | X | look | eyes |\\n| 8 | Sound | X | hear | gate |\\n")',
     'os.makedirs(os.path.join(d, "workflow")); open(os.path.join(d, "workflow", "mistakes.md"), "w").write("| M10 | 4 | Grain | look |\\n| M25 | 9 | Sound | hear |\\n| M04 | 1 | Ending | read |\\n")\n'
     '    assert [x[4:7] for x in past_mistakes(d, "workflow/stages/01-story.md")] == ["M04"] and not past_mistakes(d, "workflow/stages/06-shots.md")', 1),
    ('"3-sets-look" in out', '"04-environment" in out', 1),
])
sub('guard.py', [("lab/stages/5-shot-plan.md", W + "03-preproduction.md", 1)])
sub('rec_gate.py', [("lab/MASTER-PROMPT.md section 4", "workflow/MASTER.md", 1)])
sub('send_gate.py', [('(MASTER-PROMPT: "Never send a known fault")', '("Never send a known fault")', 1), ("lab/stages/send-check.md", "workflow/send.md", 1)])
sub('waivers.py', [("settings and MASTER-PROMPT)", "settings and workflow/MASTER.md)", 1)])
