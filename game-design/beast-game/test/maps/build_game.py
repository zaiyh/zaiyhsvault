"""game.verse.in + the unchanged lobby parts -> Content/train_test_device.verse, then compiles.
First run takes the lobby parts from the current file and keeps them in lobby_parts.json."""
import json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); C = H + "/../../Content/"; KEEP = H + "/lobby_parts.json"
rd = lambda p: open(p, encoding="utf-8").read()
if not os.path.exists(KEEP):
    o = rd(C + "train_test_device.verse")
    def grab(a, b): i = o.index(a); return o[i:o.index(b, i)]
    lobby = grab("    Lobby()<suspends>:void =", "    ApplyMode():void =")
    lobby = re.sub(r'H\.SetBar\("\{ModeName\(Mode\)\}.*?"\)', 'H.SetCountdown("{ModeName(Mode)}:  LEAVING IN {BoardSeconds - I}")', lobby)
    lobby = lobby.replace("            H.HideLobby()\n", "            H.HideLobby()\n            H.SetCountdown(\"\")\n")
    start = "" if "    ListenStart():void =" in lobby else grab("    ListenStart():void =", "\n    OnStart(") + grab("\n    OnStart(", "\n\n") + "\n\n"
    json.dump({"LOBBY": lobby + start, "GETHUD": grab("    GetHud(P:player):bt_hud =", "    ShowPanel("), "PANEL": grab("    ShowPanel(P:player, H:bt_hud):void =", "    UpdateBars():void ="),
               "UNLOCK": grab("    Unlock(P:player, Id:string):void =", "    # After a stop: everyone still free")}, open(KEEP, "w"), indent=1)
parts = json.load(open(KEEP))
D = os.environ["LOCALAPPDATA"] + "/UnrealEditorFortnite/Saved/VerseProject/MyProjectBeastTrainTest/Digests/"
dig = "".join(rd(os.path.join(r, f)) for r, _, fs in os.walk(D) if "BuiltIn" not in r for f in fs if f.endswith(".verse"))
mesh = lambda n: f"Train.{n}{{Entity := E}}" if re.search(rf"\b{n}<", dig) else "cube{Entity := E}"      # cubes until the models are imported
bmesh = lambda n: f"Board.{n}{{Entity := E}}" if re.search(rf"\b{n}<", dig) else "cube{Entity := E}"   # station map boards (zaiyh 2026-12-18)
keys = json.load(open(H + "/stops/order.json"))
parts["BOARDMESH"] = "".join(f"if (I = {i}) then {bmesh('SM_Board_' + k)} else " for i, k in enumerate(keys)) + "cube{Entity := E}"
parts["RING"] = bmesh("SM_Board_Ring")
parts.update(TRACK=mesh("SM_Train_Track"), TUNNEL=mesh("SM_Train_Tunnel"), SEED=mesh("SM_Seed"), BOTTLE=mesh("SM_Bottle"), LOCKER=mesh("SM_Locker"), TABLE=mesh("SM_Table"))
snd = H + "/sound.verse.in"
parts["SOUND"] = rd(snd) if os.path.exists(snd) else '''    SetUpSound():void = {}
    Sfx(Key:string, Where:vector3):void = {}
    SfxFor(Key:string, P:player):void = {}
    SfxAll(Key:string):void = {}
    Music(Key:string, On:logic):void = {}
'''
s = rd(H + "/game.verse.in")
for k, v in parts.items(): s = s.replace(f"@@{k}@@", v.rstrip("\n") + ("\n" if k in ("LOBBY", "GETHUD", "PANEL", "UNLOCK", "SOUND") else ""))
assert "@@" not in s
open(C + "train_test_device.verse", "w", encoding="utf-8", newline="\n").write(s); print("meshes:", parts["TUNNEL"][:24], parts["SEED"][:20], "lines", s.count("\n"), flush=True)
import subprocess; subprocess.run([sys.executable, H + "/vbuild.py"])
