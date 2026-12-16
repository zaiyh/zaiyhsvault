"""one-off: walker_giant.verse Step() -> Step() steers, Pose() moves the body parts (the tunnel cutscene poses him without steering)"""
import os
P = os.path.dirname(os.path.abspath(__file__)) + "/../../Content/walker_giant.verse"; s = open(P, encoding="utf-8").read()
assert "    Pose(" not in s
def cut(t):
    global s
    assert s.count(t) == 1, (s.count(t), t[:60]); s = s.replace(t, "")
cut("        WantCrouch := if (Dist < 600.0) then 1.0 else 0.0\n")
cut("        set Clock += Dt\n")
head = "        Root.SetGlobalTransform("
i = s.index(head)
s = s[:i] + '''        Pose(Move, Dt, ?WantCrouch := if (Dist < 600.0, WantRun < 0.5) then 1.0 else 0.0)
        Move

    # Poses every part for a step of Move cm at the current Pos and Yaw. WantCrouch 1 = sinks down to peer at something.
    Pose(Move:float, Dt:float, ?WantCrouch:float = 0.0):void =
        set Clock += Dt
        Facing := MakeRotationFromYawPitchRollDegrees(Yaw, 0.0, 0.0)
''' + s[i:]
a = s.index("\n        Move\n\n    One()"); s = s[:a] + s[a + len("\n        Move\n"):]
open(P, "w", encoding="utf-8", newline="\n").write(s); print("split ok")
