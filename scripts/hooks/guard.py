"""PreToolUse hook: keeps the pen out of Claude's hand (zaiyh 2026-12-14).
1. projects/<video>/checks.json is written only by the check scripts (scripts/roblox/checklog.py). Claude's own
   Edit/Write to it is blocked, and so is a shell command that names it alongside anything that writes or deletes.
2. Stage order: no shot or camera code (projects/<video>/studio/*shots*.lua) is written before zaiyh's yes to
   the script (script_yes) and my own check of the shot plan (plan_yes; not a stop for zaiyh, 2026-12-27; no
   reviewer agent since 2026-12-29, zaiyh: "waive rules: drop the reviewer").
Exit 0 with a deny JSON blocks the call; anything else lets it through."""
import json, os, re, sys

WRITES = r"(>|Set-Content|Out-File|Add-Content|Remove-Item|Move-Item|Copy-Item|Rename-Item|New-Item|WriteAll|\.write|json\.dump|\bdel\b|\brm\b|\bmv\b|\bcp\b|git (checkout|restore|reset|rm))"


WAIVER = "Waivers are zaiyh's own words, written by scripts/hooks/zaiyh_says.py from his chat message. Never write them."


def gate(root, video, key):
    try:
        g = json.load(open(os.path.join(root, "projects", video, "gates.json"), encoding="utf-8-sig"))
    except (OSError, ValueError):
        return False
    return isinstance(g.get(key), str) and g[key].strip() != ""


def decide(tool, inp, root):
    if tool in ("PowerShell", "Bash"):
        cmd = inp.get("command", "")
        if "checks.json" in cmd and re.search(WRITES, cmd):
            return "checks.json is written only by the check scripts. Run the check itself; never edit its result."
        if "zaiyh_waivers" in cmd and re.search(WRITES, cmd):
            return WAIVER
        return None
    path = (inp.get("file_path") or inp.get("notebook_path") or "").replace("\\", "/")
    if path.endswith("/checks.json") or path == "checks.json":
        return "checks.json is written only by the check scripts. Run the check itself; never edit its result."
    if path.endswith("zaiyh_waivers.json"):
        return WAIVER
    m = re.search(r"projects/([\w.-]+)/studio/[^/]*shots[^/]*\.lua$", path, re.I)
    if m and not gate(root, m.group(1), "script_yes"):
        return (f"Shot/camera code for {m.group(1)} is locked until zaiyh approves the script (script_yes in "
                f"projects/{m.group(1)}/gates.json). Finish workflow/stages/01-story.md and send him the script first.")
    if m and not gate(root, m.group(1), "plan_yes"):
        return (f"Shot/camera code for {m.group(1)} is locked until the shot plan is checked (plan_yes in "
                f"projects/{m.group(1)}/gates.json). Finish workflow/stages/03-preproduction.md. Do not ask zaiyh: the plan is not a stop.")
    return None


def _selfcheck():
    import tempfile
    d = tempfile.mkdtemp(); os.makedirs(os.path.join(d, "projects", "v"))
    assert decide("Write", {"file_path": "C:/x/projects/v/checks.json"}, d)
    assert decide("PowerShell", {"command": "Set-Content projects/v/checks.json '{}'"}, d)
    assert decide("PowerShell", {"command": "Get-Content projects/v/checks.json"}, d) is None
    assert decide("Write", {"file_path": "C:/x/.claude/zaiyh_waivers.json"}, d) == WAIVER
    assert "locked" in decide("Edit", {"file_path": "C:\\x\\projects\\v\\studio\\v2_shots.lua"}, d)
    assert decide("Edit", {"file_path": "C:/x/projects/v/studio/Sets.lua"}, d) is None
    shots, gp = {"file_path": "C:/x/projects/v/studio/Shots.lua"}, os.path.join(d, "projects", "v", "gates.json")
    for g, word in (({"plan_yes": "ok"}, "approves the script"), ({"script_yes": "ok"}, "plan is checked")):
        with open(gp, "w") as f: json.dump(g, f)
        assert word in decide("Edit", shots, d)
    with open(gp, "w") as f: json.dump({"script_yes": "ok", "plan_yes": "ok"}, f)
    assert decide("Edit", {"file_path": "C:/x/projects/v/studio/Shots.lua"}, d) is None


if __name__ == "__main__":
    if sys.argv[1:] == ["--test"]:
        _selfcheck(); print("ok"); sys.exit(0)
    data = json.loads(sys.stdin.buffer.read().decode("utf-8-sig"))
    why = decide(data.get("tool_name", ""), data.get("tool_input") or {},
                 os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
    if why:
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny",
                                                 "permissionDecisionReason": why}}))
