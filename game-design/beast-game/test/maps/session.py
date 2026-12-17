"""start a play session (StartSession, wait Connected, StartGame), then print only the BT| log lines. Never touches the client's input."""
import sys, time
from ue import t
S, L = "ValkyrieFortniteToolset.SessionToolset", "ConsoleToolset.LogsToolset"
st = lambda: str(t(S, "GetSessionStatus", {})[0])
if "Connected" not in st() or "logs" not in sys.argv:
    try: t(S, "StartSession", {})
    except Exception as e: print("StartSession said:", str(e)[:160])
    for _ in range(90):
        if st() == "Connected": break
        time.sleep(5)
    print("status", st())
    if "Connected" not in st(): print(t(L, "GetLogEntries", {"category": "", "maxEntries": 5, "pattern": "UEFNValidation"})[0]); sys.exit(1)
    time.sleep(5); t(S, "StartGame", {}); time.sleep(40)
r = t(L, "GetLogEntries", {"category": "", "maxEntries": 0, "pattern": "BT|"})[0]
lines = [str(x.get("message", x) if isinstance(x, dict) else x) for x in (r if isinstance(r, list) else r.get("entries", []) if isinstance(r, dict) else str(r).splitlines())]
print(len(lines), "BT lines"); [print(l[-160:]) for l in lines[-25:]]
