"""PreToolUse hook on SendUserFile: no video reaches zaiyh until its SEND CHECK is written down.
(MASTER-PROMPT: "Never send a known fault." Before this, the check was a memory, and videos went out unchecked.)

A video (.mp4/.mov/.webm) may be sent only when some projects/<video>/gates.json has
  "sent": {"<file name>": "video_check PASS, look_check PASS, overlap 0 LENS, sheets read, ..."}
with a non-empty note for that exact file name. Stills and documents pass freely."""
import glob, json, os, sys

VIDEO = (".mp4", ".mov", ".webm")


def checked_names(root):
    names = set()
    for gp in glob.glob(os.path.join(root, "projects", "*", "gates.json")):
        try:
            sent = json.load(open(gp, encoding="utf-8-sig")).get("sent") or {}
        except (OSError, ValueError):
            continue
        names |= {k for k, v in sent.items() if isinstance(v, str) and v.strip()}
    return names


def decide(files, root):
    vids = [os.path.basename(f) for f in files if f.lower().endswith(VIDEO)]
    if not vids:
        return None
    ok = checked_names(root)
    miss = [v for v in vids if v not in ok]
    if miss:
        return ("Send blocked: no SEND CHECK recorded for " + ", ".join(miss) + ". Run video_check / look_check / "
                "overlap_check and the SEND CHECK list in lab/MASTER-PROMPT.md, then add the results under "
                '"sent": {"<file name>": "<what passed>"} in projects/<video>/gates.json. Never send a known fault.')
    return None


def _selfcheck():
    import tempfile
    d = tempfile.mkdtemp(); os.makedirs(os.path.join(d, "projects", "v"))
    assert decide(["a.png"], d) is None
    assert "a.mp4" in decide(["out/a.mp4"], d)
    json.dump({"sent": {"a.mp4": "video_check PASS"}}, open(os.path.join(d, "projects", "v", "gates.json"), "w"))
    assert decide(["C:/x/out/a.mp4"], d) is None
    assert "b.mp4" in decide(["a.mp4", "b.mp4"], d)


if __name__ == "__main__":
    if sys.argv[1:] == ["--test"]:
        _selfcheck(); print("ok"); sys.exit(0)
    data = json.loads(sys.stdin.buffer.read().decode("utf-8-sig"))
    files = (data.get("tool_input") or {}).get("files") or []
    why = decide(files, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
    if why:
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny",
                                                 "permissionDecisionReason": why}}))
