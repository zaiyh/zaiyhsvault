"""Empties Studio's undo list (big builds fill the memory with it): tidy.py <place>"""
import sys; sys.path[:0]=["library/mesh","scripts/roblox"]; from push import find
s=find(sys.argv[1]); print(s.luau('game:GetService("ChangeHistoryService"):ResetWaypoints() return "undo list emptied "..math.floor(game:GetService("Stats"):GetTotalMemoryUsageMb()).." MB"')); s.close()
