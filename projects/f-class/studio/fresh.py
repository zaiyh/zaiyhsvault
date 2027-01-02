"""After a Studio restart: clears the meshes that come back empty so builds make them again from the stored data. fresh.py <place name> [lean]. lean = second window: also drops every built world, to save memory."""
import sys; from pathlib import Path
V = Path(__file__).resolve().parents[3]; sys.path.insert(0, str(V / "library/mesh")); from push import find
s = find(sys.argv[1]); lean = len(sys.argv) > 2
print(sys.argv[1], s.luau('''local S=game.ServerStorage local n=0 for _,k in {"MeshCache","SurfCache","BakedCache"%s} do local f=S:FindFirstChild(k) if f then n+=#f:GetChildren() f:ClearAllChildren() end end
%s for _,x in workspace:GetChildren() do if x.Name:match("^SET_") or x.Name=="PLACEPEOPLE" then x:Destroy() end end return n.." cleared" ''' % (',"Worlds"' if lean else "", "")))
