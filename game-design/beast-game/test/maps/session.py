"""start a play session (StartSession, wait Connected, StartGame), then print only the BT| log lines. Never touches the client's input.
python session.py [nostart|logs]   fresh MCP session per call: the cook makes a long-lived one go stale (HTTP 400)"""
import json, sys, time
from mcp import call
S, L = "ValkyrieFortniteToolset.SessionToolset", "ConsoleToolset.LogsToolset"
def c(ts, tool, a={}):
    for _ in range(120):
        try: r = call("call_tool", {"toolset_name": ts, "tool_name": tool, "arguments": a})
        except Exception as e: r = "slow task " + str(e)[:80]
        if "slow task" not in r: return r
        time.sleep(5)
    return r
def st():
    r = c(S, "GetSessionStatus"); return "OK" if "Connected" in r and "Disconnected" not in r and "Updating" not in r else r
if "logs" not in sys.argv:
    if "nostart" not in sys.argv: print("StartSession:", c(S, "StartSession")[:120])
    for _ in range(90):
        if st() == "OK": break
        time.sleep(5)
    print("status", st()[:120])
    if st() != "OK": print(c(L, "GetLogEntries", {"logCategory": "", "maxEntries": 5, "pattern": "UEFNValidation"})[:600]); sys.exit(1)
    time.sleep(5); print("StartGame:", c(S, "StartGame")[:120]); time.sleep(45)
r = c(L, "GetLogEntries", {"logCategory": "", "maxEntries": 0, "pattern": "BT|"})
lines = [l for l in r.replace("\\n", "\n").splitlines() if "BT|" in l]
print(len(lines), "BT lines"); [print(l[l.find("BT|"):][:160]) for l in lines[-25:]]
