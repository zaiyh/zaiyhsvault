"""One configured Audio Player device per BT_ sound (label SND_<sound>). Safe to re-run: reuses devices that exist, reads every option back."""
import sys, json
sys.path.insert(0, r"C:/Users/isaia/Documents/Fortnite Projects/MyProjectBeastTrainTest/Saved/bt")
from ue import *
CD, OB = "CreativeDeviceTools.CreativeDeviceSubsystem", "EditorToolset.ObjectToolset"; D = "/2c5cb15c-15b3-487f-a6c5-0e3a346f9c6e/Sound"
PID = "/CRD_AudioPlayer/SetupAssets/PID_CP_Devices_CRD_AudioPlayer.PID_CP_Devices_CRD_AudioPlayer"
FLAT = {"Can Be Heard By": "Instigator Only", "Play Location": "Instigating Player", "Enable Spatialization": "False", "Enable Volume Attenuation": "False"}
def near(m): return {"Can Be Heard By": "Everyone", "Play Location": "Device", "Enable Spatialization": "True", "Enable Volume Attenuation": "True", "Attenuation Function": "Linear", "Attenuation Min Distance": "5.0", "Attenuation Falloff Distance": f"{m}.0"}
def loop(i, o, v=1): return {**FLAT, "LoopAudio": "True", "Restart Audio When Activated": "False", "FadeInDuration": i, "FadeOutDuration": o, "Volume": v}
SET = {"Scream": near(60), "Jumpscare": FLAT, "Growl1": near(45), "Growl2": near(45), "Breath": near(40), "Step": near(50), "Glass": near(50), "SeedPick": FLAT, "SeedIn": FLAT, "Whistle": FLAT,
       "TrainLoop": loop(1, 1.5, .7), "Heart": loop(.5, 1), "Music_Suspense": loop(3, 1.5, .7), "Music_Chase": loop(0, 2, .8), "Music_Spotted": {**FLAT, "Volume": .9}, "Door": near(45)}
BASE = {"Visible In Game": "False", "Play On Hit": "False", "Restart Audio When Activated": "True", "LoopAudio": "False", "Volume": 1, **{"AutoPlay - " + k: "False" for k in ("Waiting for Players", "Countdown", "Gameplay", "Round End", "Game End")}}
def snd(): return {a["label"]: a for a in t(LEVEL, "FindActors", {"filter": {}})[0] if a["label"].startswith("SND_BT_")}
def same(a, b):
    try: return abs(float(a) - float(b)) < 1e-3
    except ValueError: return a == str(b)
have = snd()
for i, n in enumerate(SET):
    if "SND_BT_" + n not in have: t(LEVEL, "AddToSceneFromAsset", {"assetPath": PID, "name": "SND_BT_" + n, "xform": xf(-12000, 3000 + i * 150, 50)})
have = snd(); assert len(have) == 16, sorted(have)
for i, (n, o) in enumerate(SET.items()):
    a = have["SND_BT_" + n]; p = {"refPath": a["actorPath"]}; want = {**BASE, **o}; s = f"{D}/BT_{n}.BT_{n}"; bad = []
    t(OB, "SetProperties", {"instance": p, "values": json.dumps({"audio": {"refPath": s}})})
    for k, v in want.items():
        try: t(CD, "SetClassicDeviceOption", {"devicePath": p, "optionName": k, "value": str(v)})
        except Exception as e: bad.append((k, str(e)[:200]))
    r = t(CD, "ListClassicDeviceOptions", {"devicePath": p, "categoryFilter": "", "nameFilter": ""})[0]; r = {x["name"]: x["currentValue"] for x in (r if isinstance(r, list) else r["options"])}
    bad += [(k, r.get(k), v) for k, v in {**want, "Audio": s}.items() if not same(r.get(k, ""), v)]
    c = a["bounds"]; print(n, "OK" if not bad else bad, round((c["min"]["y"] + c["max"]["y"]) / 2), r["EnabledDuringPhase"], r["AutoPlay - Create"], flush=True)
