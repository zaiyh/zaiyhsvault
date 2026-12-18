"""Triangles and LODs of our own Blender meshes (Furniture, Indoor, Station, Train, Beast). Flags heavy meshes with no LODs."""
from ue import *
SM = "EditorToolset.StaticMeshToolset"; RT = "/2c5cb15c-15b3-487f-a6c5-0e3a346f9c6e"
rows = []
for folder in ("Furniture", "Indoor", "IndoorMats", "Station", "Train", "Beast", "Giant", "Ground"):
    try: found = t("EditorToolset.AssetToolset", "FindAssets", {"filter": {"folderPath": f"{RT}/{folder}", "assetType": {"refPath": "/Script/Engine.StaticMesh"}, "maxResults": 0}})[0]
    except Exception as e: print(folder, "find err", str(e)[:120]); continue
    for a in found:
        p = a
        try:
            ref = {"refPath": p}; tri = t(SM, "GetTriangleCount", {"mesh": ref, "lodIndex": 0})[0]; lods = t(SM, "GetLodCount", {"mesh": ref})[0]
            rows.append((tri, lods, p.split(".")[-1]))
        except Exception as e: print("err", p[-60:], str(e)[:160]); break
for r in sorted(rows, reverse=True)[:30]: print(*r)
print("meshes", len(rows), "over 5k tris with 1 LOD:", sum(1 for r in rows if r[0] > 5000 and r[1] == 1))
