"""Files the independent reviewer's report as evidence and ticks the "review" box (2026-12-26). The verdict is worked out from
the report's own lines, not from its word "PASS": an open Critical or Major, a score under 80, movement not judged on a clip, or no list of what was
opened = FAIL.
usage: review_record.py projects/<video> <report.txt> <the reviewed clip.mp4 | stills folder>
The report is copied to projects/<video>/reviews/. Paste the reviewer's words exactly; never edit a report to pass."""
import os, re, sys, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "roblox"))
BAR = 80


def judge(t, clip):
    """(ok, summary, why not)"""
    m = re.search(r"^\W*SCORE\W+(\d+)", t, re.M); score = int(m.group(1)) if m else None; why = []
    n = {k: len(re.findall(rf"^\W*\[?{k}\b(?!\s*:?\s*none)", t, re.M | re.I)) for k in ("Critical", "Major", "Minor")}
    parts = re.search(r"^\W*PARTS\W+(.+)$", t, re.M); nums = [int(x) for x in re.findall(r"\b\d{1,3}\b", parts.group(1))] if parts else []
    if score is None: why.append("no SCORE line")
    elif score < BAR: why.append(f"score {score} under {BAR}")
    if not parts: why.append("no PARTS line")
    elif nums and score is not None and score > min(nums): why.append(f"score {score} is above its lowest part {min(nums)}")
    if n["Critical"] or n["Major"]: why.append(f"{n['Critical']} Critical and {n['Major']} Major still open")
    if not re.search(r"^\W*VERDICT\W+PASS", t, re.M): why.append("the reviewer did not say PASS")
    if not re.search(r"^\W*CHECKED\W+\w", t, re.M): why.append("no list of what was opened")
    if clip and (not parts or re.search(r"movement\W+UNVERIFIED", parts.group(1), re.I)): why.append("movement not judged")
    return not why, f"score {score}, {n['Critical']} critical, {n['Major']} major, {n['Minor']} minor", why


def main():
    import checklog
    proj, rep, target = sys.argv[1:4]; t = open(rep, encoding="utf-8").read(); assert os.path.exists(target), "what was reviewed? " + target
    clip = target.lower().endswith((".mp4", ".mov", ".webm")); ok, s, why = judge(t, clip)
    d = os.path.join(proj, "reviews"); os.makedirs(d, exist_ok=True)
    p = os.path.join(d, time.strftime("%Y-%m-%d %H%M ") + re.sub(r"[^\w -]", "", os.path.splitext(os.path.basename(target.rstrip("/\\")))[0])[:50] + ".md")
    open(p, "w", encoding="utf-8").write(f"Reviewed: {target}\n\n{t}\n"); print("saved", p, "|", s, "|", "; ".join(why) or "nothing open")
    # a review of stills is its own box: it never stands in for a review of the clip
    checklog.record("review" if clip else "review_stills", ok, s + (": " + "; ".join(why) if why else ""), f"{proj}|{os.path.basename(target)}"); sys.exit(0 if ok else 1)


def _selfcheck():
    good = "VERDICT: PASS\nSCORE: 84\nPARTS: technical 90, picture 88, movement 84\nFAULTS:\n- [Minor] f3 s1 x\nCHECKED: all pages\n"
    assert judge(good, True)[0]
    assert not judge(good.replace("[Minor]", "[Major]"), True)[0] and not judge(good.replace("SCORE: 84", "SCORE: 89"), True)[0]
    assert not judge(good.replace("84", "79"), True)[0] and not judge(good.replace("movement 84", "movement UNVERIFIED").replace("84", "88"), True)[0]
    assert not judge(good.replace("CHECKED: all pages\n", ""), True)[0] and not judge("looks great", True)[0]


if __name__ == "__main__":
    if sys.argv[1:] == ["--test"]: _selfcheck(); print("ok")
    else: main()
