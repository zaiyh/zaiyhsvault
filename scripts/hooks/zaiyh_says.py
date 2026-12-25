"""UserPromptSubmit hook: runs on zaiyh's own chat message, never on anything Claude writes. A line that starts with
"waive <key>[, <key>]: <why>" records a 12-hour waiver for the live video (scripts/hooks/waivers.py). Stdout is shown
to Claude, so it knows what was waived and until when. Messages from a helper agent are
ignored, and so is everything the app or another session puts in the chat (waivers.typed)."""
import json, os, sys
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, here); sys.path.insert(0, os.path.join(here, "..", "roblox"))
import waivers
from checklog import video_for


def handle(data, root):
    if data.get("agent_id") or data.get("agent_type"):   # a helper agent's prompt is not zaiyh
        return ""
    out = []
    video = video_for(None, root)
    for keys, words in waivers.parse(data.get("prompt", "")):
        waivers.add(root, keys, video, words)
        out.append(f"zaiyh waived {', '.join(keys)} for {video} for {waivers.HOURS} hours (his words: \"{words}\"). "
                   "Only what he named is waived; every other hook and rule stands.")
    return "\n".join(out)


def _selfcheck():
    import tempfile
    d = tempfile.mkdtemp(); os.makedirs(os.path.join(d, "projects", "v")); json.dump({}, open(os.path.join(d, "projects", "v", "gates.json"), "w"))
    assert handle({"prompt": "looks good"}, d) == ""
    assert handle({"prompt": "waive shot_mix: fine", "agent_id": "a1"}, d) == "" and waivers.active(d, "shot_mix", "v") is None
    assert "shot_mix" in handle({"prompt": "waive shot_mix: fine"}, d) and waivers.active(d, "shot_mix", "v")


if __name__ == "__main__":
    if sys.argv[1:] == ["--test"]:
        _selfcheck(); print("ok"); sys.exit(0)
    try:
        data = json.loads(sys.stdin.buffer.read().decode("utf-8-sig"))
        msg = handle(data, os.path.join(here, "..", ".."))
        if msg:
            print(msg)
    except Exception as e:   # never block zaiyh's message
        print(f"zaiyh_says.py error: {e}", file=sys.stderr)
