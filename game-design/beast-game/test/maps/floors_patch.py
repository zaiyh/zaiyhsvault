"""2-floor support (2026-12-18, not used by any map yet): waypoints get a height (stop_data.NavZ, empty = flat map), the beast
climbs toward its target's height, routes between floors only over the waypoint graph (stairs = linked waypoints), and he
can't see you on another floor. Flat maps behave exactly as before (every new branch is gated on NavZ being filled)."""
import shutil
G = "game.verse.in"; W = "../../Content/walker_giant.verse"; GS = "gen_stops.py"
def patch(f, pairs):
    s = open(f, encoding="utf-8").read(); shutil.copy(f, f + ".bak_floors")
    for a, b in pairs:
        assert s.count(a) == 1, (f, a[:70]); s = s.replace(a, b)
    open(f, "w", encoding="utf-8", newline="\n").write(s); print("patched", f)
patch(GS, [('''    Nav:[]tuple(float, float)
    Links:[][]int
''', '''    Nav:[]tuple(float, float)
    Links:[][]int
    # Height (cm) of each waypoint, for maps with more than one floor; empty = every waypoint on the ground.
    NavZ:[]float = array{}
''')])
patch(W, [('''    var Hidden:logic = false
''', '''    var Hidden:logic = false
    # Multi-floor maps: he follows his target's height (up and down stairs). Off = stays on the ground as before.
    var Climb:logic = false
'''), ('''        set Pos = Pos + vector3{Forward := 1.0, Left := 0.0, Up := 0.0} * Facing * Move
''', '''        set Pos = Pos + vector3{Forward := 1.0, Left := 0.0, Up := 0.0} * Facing * Move
        if (Climb?, Dist > 1.0):                                         # rise or drop in step with the distance walked (stairs)
            set Pos = Pos + vector3{Forward := 0.0, Left := 0.0, Up := (Target.Up - Pos.Up) * Min(1.0, Move / Dist)}
''')])
patch(G, [('''    var NavDist:[]int = array{}
''', '''    var NavDist:[]int = array{}
    var NavZ:[]float = array{}
    # A storey is 7 m; within 3.5 m of height counts as the same floor (stair waypoints sit in between).
    FloorGapCm:float = 350.0
'''), ('''        set Links = S.Links
        set NavTo = -1
''', '''        set Links = S.Links
        set NavZ = S.NavZ
        set NavTo = -1
'''), ('''        G := MakeWalkerGiant(Sim, AtStop(S, BeastStart, 0.0, 0.0))
''', '''        G := MakeWalkerGiant(Sim, AtStop(S, BeastStart, 0.0, 0.0))
        set G.Climb = if (S.NavZ.Length > 0) then true else false
'''), ('''    NavAt(I:int)<transacts>:vector3 =
        if (N := Nav[I]) then V(N(0), N(1), 0.0) else V(0.0, 0.0, 0.0)
''', '''    NavAt(I:int)<transacts>:vector3 =
        if (N := Nav[I]) then V(N(0), N(1), if (Z := NavZ[I]) then Z else 0.0) else V(0.0, 0.0, 0.0)

    # Same floor (always true on flat maps).
    SameFloor(A:vector3, B:vector3)<transacts><decides>:void =
        NavZ.Length = 0 or Abs(A.Up - B.Up) < FloorGapCm

    # Flat distance, plus a big cost for each metre of height on multi-floor maps (the nearest waypoint is on your floor).
    NavCost(P:vector3, I:int)<transacts>:float =
        N := NavAt(I)
        Flat(P, N) + (if (NavZ.Length > 0) then 4.0 * Abs(P.Up - N.Up) else 0.0)
'''), ('''        for (I -> N : Nav, D := Flat(P, V(N(0), N(1), 0.0)), D < BestD):
''', '''        for (I -> N : Nav, D := NavCost(P, I), D < BestD):
'''), ('''        if (Nav.Length = 0 or not Walled[From, To]):
''', '''        if (Nav.Length = 0 or (SameFloor[From, To] and not Walled[From, To])):
'''), ('''            if (Flat(From, NavAt(B)) < 300.0):
''', '''            if (Flat(From, NavAt(B)) < 300.0, SameFloor[From, NavAt(B)]):
'''), ('''                for (I -> N : Nav, P := V(N(0), N(1), 0.0), F := Flat(From, P), F < 1600.0, F > 150.0, DI := NavDist[I], DI >= 0, not Walled[From, P]):
''', '''                for (I -> N : Nav, P := NavAt(I), F := Flat(From, P), F < 1600.0, F > 150.0, DI := NavDist[I], DI >= 0, SameFloor[From, P], not Walled[From, P]):
'''), ('''            Clear := if (Blocked[G.Pos, Here]) then false else true
''', '''            Clear := if (Blocked[G.Pos, Here] or not SameFloor[G.Pos, Here]) then false else true
''')])
