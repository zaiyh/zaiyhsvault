"""Validate every asset in the project the way Launch Session does (batches of 200). python validate_all.py"""
import json
from ue import t
r = t("EditorToolset.AssetToolset", "FindAssets", {"filter": {"folderPath": "/2c5cb15c-15b3-487f-a6c5-0e3a346f9c6e", "bRecursive": True, "maxResults": 100000}})[0]
paths = [a if isinstance(a, str) else (a.get("refPath") or a.get("path") or json.dumps(a)) for a in (r if isinstance(r, list) else r.get("assets", []))]
paths = [p.split(".")[0] if isinstance(p, str) else p for p in paths]
print("assets", len(paths), flush=True)
out = []
for i in range(0, len(paths), 200): out.append(t("EditorToolset.AssetToolset", "ValidateAssets", {"assetPaths": paths[i:i + 200]}))
s = json.dumps(out); print(s[:1500])
