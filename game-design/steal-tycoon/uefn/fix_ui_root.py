# Run inside UEFN (execute_python). Re-run after EVERY HypeHUD export.
# Why: HypeHUD's root is a ScaleBox (ScaleToFit). Fortnite's player UI gives a non-canvas root its desired size
# (1920x1080 x the game's UI scale), so the screens overflowed right/bottom in zaiyh's 2026-12-20 playtest
# (cash, TOP LABS, door chip off-screen; every popup cut off). Fix: a CanvasPanel root ("WScreen", fills the
# viewport) with the ScaleBox anchored to fill it, so ScaleToFit fits the 1920x1080 artboard to any screen.
import json, unreal
X = unreal
UMG = "UMGEditor.WidgetBlueprintEditorSubsystem"


def tool(name, args):
    r = X.ToolsetRegistry.execute_tool(UMG, name, json.dumps(args))
    return r.get_value_as_json_string(), str(r.error)


def fix(path):
    bp = X.load_asset(path)
    obj = path.split(".")[0] + "." + path.split("/")[-1].split(".")[0]
    sc = X.find_object(None, obj + ":WidgetTree.WRoot")
    if sc is None:
        return path, "no WRoot"
    if not isinstance(sc.slot, X.CanvasPanelSlot):   # not wrapped yet (a fresh export puts WRoot back at the root)
        v, e = tool("WrapWidgets", {"widgetBlueprint": {"refPath": obj}, "widgets": [{"refPath": obj + ":WidgetTree.WRoot"}],
                                     "wrapperClass": {"refPath": "/Script/UMG.CanvasPanel"}})
        if not isinstance(X.find_object(None, obj + ":WidgetTree.WRoot").slot, X.CanvasPanelSlot):
            return path, "wrap failed " + e + " " + str(v)[:200]
    sc = X.find_object(None, obj + ":WidgetTree.WRoot")
    s = sc.slot
    if not isinstance(s, X.CanvasPanelSlot):
        return path, "WRoot slot is " + s.get_class().get_name()
    s.set_anchors(X.Anchors(minimum=X.Vector2D(0, 0), maximum=X.Vector2D(1, 1)))
    s.set_offsets(X.Margin(0, 0, 0, 0))
    s.set_alignment(X.Vector2D(0, 0))
    v, e = tool("CompileWidgetBlueprint", {"widgetBlueprint": {"refPath": obj}})
    pkg = bp.get_package()
    pkg.modify()
    X.EditorLoadingAndSavingUtils.save_packages([pkg], False)
    return path, "ok " + (e if e not in ("None", "") else "")


ROOT = "/501b7e32-197f-4918-85fb-e556f28c8ee5/HypeHUD"
DESIGNS = ["MonsterLabHUD", "ItemShop", "Collection", "LabStore", "LabLooks", "WaveShop", "FuseMachine", "Keypad", "Rebirth", "LuckySpin",
           "MonsterCard", "Settings", "LuckShop", "MonsterShop"]
OUT = [fix("%s/%s/WBP_%s" % (ROOT, d, d)) for d in DESIGNS]
