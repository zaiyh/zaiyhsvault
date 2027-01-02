"""What is in the open place, to compare before a save and after a reopen: inventory.py [place name]. Prints each folder with its number of things. Changes nothing."""
import sys; from pathlib import Path
V = Path(__file__).resolve().parents[3]; sys.path.insert(0, str(V / "library/mesh")); from push import find
s = find(sys.argv[1] if len(sys.argv) > 1 else "f-class")
print(s.luau('''local o={} for _,r in {game.ServerStorage,workspace} do for _,x in r:GetChildren() do local e=0 for _,d in x:GetDescendants() do if d:IsA("MeshPart") and d.MeshId=="" then e+=1 end end
table.insert(o,("%s/%s %s: %d children, %d in all, %d code-made meshes"):format(r.Name,x.Name,x.ClassName,#x:GetChildren(),#x:GetDescendants(),e)) end end table.sort(o) return table.concat(o,"\\n")'''))
