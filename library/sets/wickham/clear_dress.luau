-- removes all dressing so a new layout can be judged bare. Run: run_wick.py clear_dress
for _, n in { "Dress1", "Dress2", "Dress3", "Dress4", "Life", "Interiors", "Nature", "Bridge" } do local o = root:FindFirstChild(n); if o then o:Destroy() end end
return "dressing cleared"
