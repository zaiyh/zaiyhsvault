using { /Fortnite.com/Devices }
using { /Fortnite.com/Devices/CreativeAnimation }
using { /UnrealEngine.com/Temporary/SpatialMath }
using { /Verse.org/Assets }
using { /Verse.org/Colors }
using { /Verse.org/Random }
using { /Verse.org/Simulation }

# What everyone sees and hears when a mutation wave or an event is on (zaiyh 2026-12-22: "overwhelming"). A giant energy wave sweeps
# down the whole map, geysers erupt as it passes, and while the wave or event lasts geysers keep going off, orbs float over the belt,
# and storms and meteor showers throw bolts and rocks. Every prop is placed in the level under the map and only shown and moved, so
# none count toward Fortnite's 100 spawned props. Looks are the belt colours: 1 blood, 2 toxic, 3 demon, 4 meteor, 5 storm,
# 6 meltdown, 7 frozen, 8 shadow. Assets, sounds and wiring: uefn/build_wave_show.py.
WaveLook(Mutation:int)<transacts>:int = if (Mutation = 3) then 7 else if (Mutation = 5) then 8 else 2   # the three waves sold: Toxic, Frozen, Shadow

LookTint(Look:int):color =
    case (Look):
        1 => MakeColorFromSRGB(1.0, 0.15, 0.15)
        3 => MakeColorFromSRGB(1.0, 0.45, 0.1)
        4 => MakeColorFromSRGB(1.0, 0.65, 0.3)
        5 => MakeColorFromSRGB(0.55, 0.85, 1.0)
        6 => MakeColorFromSRGB(1.0, 0.35, 0.85)
        7 => MakeColorFromSRGB(0.7, 0.95, 1.0)
        8 => MakeColorFromSRGB(0.65, 0.25, 1.0)
        _ => MakeColorFromSRGB(0.45, 1.0, 0.2)

WaveMat(Look:int):material =
    if (Look = 1) then Materials.MI_Wave_Blood{}
    else if (Look = 3) then Materials.MI_Wave_Demon{}
    else if (Look = 4) then Materials.MI_Wave_Meteor{}
    else if (Look = 5) then Materials.MI_Wave_Storm{}
    else if (Look = 6) then Materials.MI_Wave_Meltdown{}
    else if (Look = 7) then Materials.MI_Wave_Frozen{}
    else if (Look = 8) then Materials.MI_Wave_Shadow{}
    else Materials.MI_Wave_Toxic{}

# What falls from the sky (uefn/build_rain.py).
RainMat(Look:int):material =
    if (Look = 1) then Materials.MI_Rain_Blood{}
    else if (Look = 3) then Materials.MI_Rain_Demon{}
    else if (Look = 4) then Materials.MI_Rain_Meteor{}
    else if (Look = 5) then Materials.MI_Rain_Storm{}
    else if (Look = 6) then Materials.MI_Rain_Meltdown{}
    else if (Look = 7) then Materials.MI_Rain_Frozen{}
    else if (Look = 8) then Materials.MI_Rain_Shadow{}
    else Materials.MI_Rain_Toxic{}
# Its sound: 0 rain, 1 fire, 2 wind.
RainNoise(Look:int)<transacts>:int = if (Look = 3 or Look = 4) then 1 else if (Look >= 7) then 2 else 0

# A prop of the show and whether it is out right now.
show_prop := class:
    Prop:creative_prop
    var Busy:logic = false

ShowProps(List:[]creative_prop):[]show_prop = for (P : List) do show_prop{Prop := P}

wave_show := class:
    Wall:creative_prop
    Rain:creative_prop
    RainSounds:[]audio_player_device
    Geysers:[]show_prop
    Rocks:[]show_prop
    Bolts:[]show_prop
    Rumble:audio_player_device
    Thunder:audio_player_device
    Boom:audio_player_device
    Ground:vector3        # start of the belt, on the ground
    var Sweeping:logic = false
    var Scene:int = 0     # goes up each time the look changes; everything from the old look then stops

    HideAll():void =
        Wall.Hide()
        Rain.Hide()
        for (P : Geysers + Rocks + Bolts) do P.Prop.Hide()

    At(X:float, Y:float, Z:float)<transacts>:vector3 = Ground + vector3{X := X, Y := Y, Z := Z}

    # Beside the belt, between the machines (which stand at 2900, 6100 and 9300 along the map).
    Spot(Far:float):vector3 =
        Side := if (GetRandomInt(0, 1) = 0) then 1.0 else -1.0
        vector3{X := 1300.0 + 3200.0 * GetRandomInt(0, 3) + GetRandomFloat(-800.0, 800.0), Y := Side * GetRandomFloat(700.0, Far), Z := Ground.Z}

    # The next prop of a set that isn't in use, or none.
    Take(Set:[]show_prop):?show_prop =
        var Got:?show_prop = false
        for (P : Set, not Got?, not P.Busy?) do set Got = option{P}
        if (P := Got?) then set P.Busy = true
        Got

    Release(P:show_prop):void =
        P.Prop.Hide()
        set P.Busy = false

    # The big wave, 8 seconds from the lab building to the far end. A bought one comes twice, with geysers on both sides.
    Sweep(Look:int, ?Paid:logic = false)<suspends>:void =
        loop:   # there is one wall: a second wave waits its turn (it was skipped, also when someone had paid for it)
            if (not Sweeping?) then break
            Sleep(0.5)
        set Sweeping = true
        defer { set Sweeping = false }
        OneWave(Look, Paid)
        if (Paid?) then OneWave(Look, Paid)

    OneWave(Look:int, Paid:logic)<suspends>:void =
        From := -1000.0
        Dist := 15000.0
        Secs := 6.0
        Wall.SetMaterial(WaveMat(Look))
        if (Wall.TeleportTo[At(From, 0.0, -2000.0), IdentityRotation()]) {}
        Wall.Show()
        if (Anim := Wall.GetAnimationController[]):   # drawn on every frame; MoveTo only moves on server ticks
            Anim.SetAnimation(array{WallKey(0.0, 2000.0, 1.0), WallKey(Dist, 0.0, Secs), WallKey(1200.0, -2000.0, 0.8)}, ?Mode := animation_mode.OneShot)
            Anim.Play()
            Print("ML wave: smooth ON")
        else:
            Print("ML wave: smooth off")
            spawn{ SlideWall(From, Dist, Secs) }
        Sleep(1.0)
        var X:float = From
        var Next:int = 0
        for (N := 1..60):
            set X = From + Dist * (N * 0.1 / Secs)
            if (X > 1500.0 * (Next + 1)):
                Side := if (Mod[Next, 2] = 0) then 1.0 else -1.0
                spawn{ Erupt(At(1500.0 * (Next + 1), Side * 850.0, 0.0), Look, if (Paid?) then 1.2 else 2.5) }
                if (Paid?) then spawn{ Erupt(At(1500.0 * (Next + 1), Side * -850.0, 0.0), Look, 1.2) }
                set Next += 1
            Sleep(Secs / 60.0)
        Sleep(0.9)
        Wall.Hide()

    WallKey(X:float, Z:float, Secs:float):keyframe_delta =
        keyframe_delta{DeltaLocation := vector3{X := X, Y := 0.0, Z := Z}, DeltaRotation := IdentityRotation(), DeltaScale := vector3{X := 1.0, Y := 1.0, Z := 1.0}, Time := Secs, Interpolation := InterpolationTypes.Linear}

    SlideWall(From:float, Dist:float, Secs:float)<suspends>:void =
        Wall.MoveTo(At(From, 0.0, 0.0), IdentityRotation(), 1.0)
        Wall.MoveTo(At(From + Dist, 0.0, 0.0), IdentityRotation(), Secs)

    # One fountain of energy: up in half a second, stays, sinks back.
    Erupt(Where:vector3, Look:int, Hold:float)<suspends>:void =
        Free := Take(Geysers)
        if (Out := Free?):
            G := Out.Prop
            Low := Where - vector3{X := 0.0, Y := 0.0, Z := 1500.0}
            G.SetMaterial(WaveMat(Look))
            if (G.TeleportTo[Low, IdentityRotation()]) {}
            G.Show()
            G.MoveTo(Where, IdentityRotation(), 0.45)
            Sleep(Hold)
            G.MoveTo(Low, IdentityRotation(), 0.8)
            Release(Out)

    # A rock out of the sky: it hits the grass with a splash of sparks and a boom you hear near it.
    DropRock(P:player, Look:int)<suspends>:void =
        Free := Take(Rocks)
        if (Out := Free?):
            R := Out.Prop
            Where := Spot(2100.0)
            if (R.TeleportTo[Where + vector3{X := 1400.0, Y := 700.0, Z := 4200.0}, IdentityRotation()]) {}
            R.Show()
            R.MoveTo(Where, IdentityRotation(), 1.0)
            Bang(P, Where, Look)
            Release(Out)

    Bang(P:player, Where:vector3, Look:int):void =
        if (Boom.TeleportTo[Where, IdentityRotation()]) {}
        Boom.Play()
        spawn{ SlapSplat(P, FromVector3(Where + vector3{X := 0.0, Y := 0.0, Z := 80.0}), ?Tint := LookTint(Look), ?Size := 6.0) }

    DropBolt(P:player, Look:int)<suspends>:void =
        Free := Take(Bolts)
        if (Out := Free?):
            B := Out.Prop
            Where := Spot(2100.0)
            if (B.TeleportTo[Where, IdentityRotation()]) {}
            Thunder.Play()
            spawn{ SlapSplat(P, FromVector3(Where + vector3{X := 0.0, Y := 0.0, Z := 80.0}), ?Tint := LookTint(Look), ?Size := 6.0) }
            for (N := 1..2):
                B.Show()
                Sleep(0.16)
                B.Hide()
                Sleep(0.12)
            Release(Out)

    # The look changed: 0 = back to normal. P is any player still here (particles are added through one).
    Start(P:player, Look:int):void =
        set Scene += 1
        Rumble.Stop()
        for (S : RainSounds) do S.Stop()
        if (Look <= 0) then Rain.Hide()
        else:
            Rain.SetMaterial(RainMat(Look))
            Rain.Show()
            if (S := RainSounds[RainNoise(Look)]) then S.Play()
        if (Look > 0):
            Rumble.Play()
            for (N := 0..7):
                Side := if (Mod[N, 2] = 0) then 1.0 else -1.0
                spawn{ Orbs(P, At(900.0 + 1500.0 * N, Side * 620.0, 20.0), Look, Scene) }
            spawn{ Keep(P, Look, Scene) }

    Keep(P:player, Look:int, Mine:int)<suspends>:void =
        Sleep(7.0)   # the big wave goes first
        loop:
            if (Mine <> Scene) then break
            spawn{ Erupt(Spot(1300.0), Look, 2.0) }
            if (Look = 4 or Look = 6) then spawn{ DropRock(P, Look) }
            Sleep(GetRandomFloat(1.5, 2.5))
            if (Mine <> Scene) then break
            if (Look = 5 or Look = 6) then spawn{ DropBolt(P, Look) }
            spawn{ Erupt(Spot(1300.0), Look, 2.0) }
            Sleep(GetRandomFloat(2.5, 4.0))

    Orbs(P:player, Where:vector3, Look:int, Mine:int)<suspends>:void =
        Fx := StartOrbs(P, FromVector3(Where), Look, LookTint(Look))
        loop:
            Sleep(1.0)
            if (Mine <> Scene) then break
        StopOrbs(Fx)
