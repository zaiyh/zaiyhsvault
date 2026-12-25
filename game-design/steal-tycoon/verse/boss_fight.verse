using { /Fortnite.com/Characters }
using { /Fortnite.com/Devices }
using { /Fortnite.com/Devices/CreativeAnimation }
using { /UnrealEngine.com/Temporary/SpatialMath }
using { /Verse.org/Colors }
using { /Verse.org/Random }
using { /Verse.org/Simulation }

# The Spiral Lord boss event (zaiyh 2026-12-23: "spiral boss event", option C, "the whole sky should look like a universe", "give him some new
# animations", "he's droppin mini universes"). The giant behind the wall leaps over it, everyone slaps his feet together, jumps his
# shockwaves and grabs the mini universes he throws. Beat him in time: cash by how much you hit and a Secret (or better) on the belt.
# The seconds below belong to the clips in blender/boss_anims.py; assets and wiring: uefn/build_boss.py.
BossTint:color = MakeColorFromSRGB(0.78, 0.45, 1.0)

boss_fight := class:
    Game:monster_lab_game
    Orbs:[]show_prop
    var Hp:float = 0.0
    var Full:float = 1.0
    var Shown:float = 1.0              # the bar slides to the real health
    var Up:logic = false               # he can be slapped
    var Tip:string = ""
    var Dealt:[player]float = map{}

    Now()<transacts>:float = GetSimulationElapsedTime()
    Until(T:float)<suspends>:void = Sleep(Max(0.0, T - Now()))
    Stand()<transacts>:transform = transform{Translation := Game.BossSpot, Rotation := Game.BossStatue.GetTransform().Rotation, Scale := vector3{X := Game.BossSize, Y := Game.BossSize, Z := Game.BossSize}}
    # Beaten, or the time is nearly up, or the meltdown cut in.
    Over()<transacts>:logic = if (Hp <= 0.0 or Game.EventNow <> Game.BossIdx() or Game.EventLeft <= 6.0) then true else false

    Run()<suspends>:void =
        Home := Game.BossStatue.GetTransform()
        set Dealt = map{}
        set Shown = 1.0
        set Tip = "HE'S COMING OVER THE WALL!"
        set Game.BossLive = true       # trait effects make room for him (100-prop limit)
        spawn{ Bar() }
        Sleep(0.6)
        Game.ShowUniverse()
        Sleep(1.4)
        Came := Put(Game.BossEnter, Home)
        if (In := Came?):
            Game.BossStatue.Hide()
            spawn{ Leap(In, Home, Stand()) }
            T := Now()
            Until(T + 2.42)
            spawn{ Shock(false) }
            Throw(4)
            Until(T + 3.85)
            Game.BossRoar.Play()
            SetHealth()
            Until(T + 5.0)
            Standing := Put(Game.BossFight, Stand())
            if (Body := Standing?):
                Sleep(0.1)             # both are in the same pose, so nobody sees the swap
                In.Dispose()
                set Tip = "SLAP HIS FEET!"
                set Up = true
                race:
                    Moves(Now() - 0.1)
                    loop:
                        Sleep(0.1)
                        if (Over()?) then break
                set Up = false
                if (Hp <= 0.0) then Beaten(Body) else Escape(Body, Home)
            else:
                In.Dispose()
        Game.BossStatue.Show()
        set Game.BossLive = false
        if (Game.EventNow = Game.BossIdx()):   # else the meltdown cut in and the sky is its own by now
            Game.UniverseDome.Hide()
            set Game.EventLeft = 0.0

    # Everyone together needs about BossSlaps slaps with the best hand here; each extra player counts for half, so friends make it easier.
    SetHealth():void =
        var Sum:float = 0.0
        var Best:float = 9.0
        for (P : Game.GetPlayspace().GetPlayers()):
            Hit := Game.SlapPush(P)
            set Sum += Hit
            set Best = Max(Best, Hit)
        set Full = Game.BossSlaps * (Best + Max(Best, Sum)) / 2.0
        set Hp = Full

    Put(Asset:creative_prop_asset, At:transform):?creative_prop =
        Result := SpawnProp(Asset, At)
        if (not Result(0)?) then Print("ML boss spawn FAILED")
        Result(0)

    Key(Move:vector3, Size:vector3, Secs:float, Curve:cubic_bezier_parameters):keyframe_delta =
        keyframe_delta{DeltaLocation := Move, DeltaRotation := IdentityRotation(), DeltaScale := Size, Time := Secs, Interpolation := Curve}

    # Over the wall in the Enter clip: crouch 1 s, up 0.72 s, down 0.7 s. The way back is the same clip.
    Leap(P:creative_prop, From:transform, To:transform)<suspends>:void =
        Half := (To.Translation - From.Translation) * 0.5
        High := vector3{X := 0.0, Y := 0.0, Z := 2400.0}
        K := Sqrt(To.Scale.X / From.Scale.X)
        Size := vector3{X := K, Y := K, Z := K}
        One := vector3{X := 1.0, Y := 1.0, Z := 1.0}
        if (Anim := P.GetAnimationController[]):
            Anim.SetAnimation(array{Key(vector3{}, One, 1.0, InterpolationTypes.Linear), Key(Half + High, Size, 0.72, InterpolationTypes.EaseOut), Key(Half - High, Size, 0.7, InterpolationTypes.EaseIn)}, ?Mode := animation_mode.OneShot)
            Anim.Play()
        else:
            Print("ML boss: smooth off")
            Sleep(1.0)
            P.MoveTo(transform{Translation := From.Translation + Half + High, Rotation := From.Rotation, Scale := From.Scale * K}, 0.72)
            P.MoveTo(To, 0.7)

    # The 12-second loop of the Fight clip.
    Moves(Start:float)<suspends>:void =
        var T:float = Start
        loop:
            Until(T + 3.8)
            set Tip = "JUMP OVER THE SHOCKWAVE!"
            Until(T + 5.1)
            spawn{ Shock(true) }
            Throw(3)
            Until(T + 6.6)
            set Tip = "SLAP HIS FEET!"
            Until(T + 9.25)
            set Tip = "GRAB THE MINI UNIVERSES!"
            Throw(5)
            Until(T + 11.9)
            set Tip = "SLAP HIS FEET!"
            Until(T + 12.0)
            set T += 12.0

    # A ring of energy from his feet, 3 m to 24 m in 1.2 s. It throws back everyone it reaches who isn't in the air.
    Shock(Hurts:logic)<suspends>:void =
        Mid := Game.BossSpot
        Ring := Game.BossRing
        if (S := Game.Stage?, P := Game.GetPlayspace().GetPlayers()[0]) then S.Bang(P, Mid, 8)
        if (Ring.TeleportTo[transform{Translation := Mid, Rotation := IdentityRotation(), Scale := vector3{X := 3.0, Y := 3.0, Z := 1.4}}]) {}
        Ring.Show()
        if (Anim := Ring.GetAnimationController[]):
            Anim.SetAnimation(array{Key(vector3{}, vector3{X := 8.0, Y := 8.0, Z := 1.0}, 1.2, InterpolationTypes.Linear)}, ?Mode := animation_mode.OneShot)
            Anim.Play()
        else:
            spawn{ Grow(Ring, Mid) }
        var Passed:[]player = array{}
        for (N := 1..24):
            Sleep(0.05)
            Reach := 300.0 + 87.5 * N
            if (Hurts?):
                for (P : Game.GetPlayspace().GetPlayers(), not Passed.Find[P], FC := P.GetFortCharacter[], FC.IsActive[]):
                    D := FC.GetTransform().Translation - Mid
                    if (Flat(D) <= Reach):
                        set Passed += array{P}
                        if (not FC.IsInAir[], D.Z < 400.0) then Game.KnockFrom(P, FC, Mid, Game.BossPush, 0.5, 1.0)
        Ring.Hide()
    Grow(Ring:creative_prop, Mid:vector3)<suspends>:void =
        Ring.MoveTo(transform{Translation := Mid, Rotation := IdentityRotation(), Scale := vector3{X := 24.0, Y := 24.0, Z := 1.4}}, 1.2)

    Flat(D:vector3)<transacts>:float = Sqrt(D.X * D.X + D.Y * D.Y)

    # Fire with the glove out near him: true = the slap was his.
    Slapped(P:player, Me:transform):logic =
        D := Game.BossSpot - Me.Translation
        F := Me.Rotation.GetLocalForward()
        Len := Flat(D)
        if (Up?, Len < 1000.0, Abs(D.Z) < 600.0, Len < 450.0 or D.X * F.X + D.Y * F.Y >= Len * 0.5):
            Hit := Min(Hp, Game.SlapPush(P))
            set Hp -= Hit
            Had := if (H := Dealt[P]) then H else 0.0
            if (set Dealt[P] = Had + Hit) {}
            At := Me.Translation + F * 130.0 + vector3{X := 0.0, Y := 0.0, Z := 40.0}
            if (Game.SlapSound.TeleportTo[At, IdentityRotation()]) {}
            Game.SlapSound.Play()
            spawn{ SlapSplat(P, FromVector3(At), ?Tint := BossTint, ?Size := 2.0) }
            true
        else:
            false

    # ---------- mini universes ----------
    Throw(Count:int):void =
        for (N := 1..Count) do spawn{ Orb() }

    Orb()<suspends>:void =
        Sleep(GetRandomFloat(0.0, 0.35))
        Free := Take()
        if (Out := Free?):
            O := Out.Prop
            Side := if (GetRandomInt(0, 1) = 0) then 1.0 else -1.0
            From := Game.BossSpot + vector3{X := -300.0, Y := Side * 900.0, Z := 2300.0}
            Land := Game.BossSpot + vector3{X := GetRandomFloat(-2300.0, -300.0), Y := Side * GetRandomFloat(600.0, 2050.0), Z := 85.0}   # on the grass in front of him, never on the belt
            Half := (Land - From) * 0.5
            High := vector3{X := 0.0, Y := 0.0, Z := 1300.0}
            One := vector3{X := 1.0, Y := 1.0, Z := 1.0}
            if (O.TeleportTo[From, IdentityRotation()]) {}
            O.Show()
            if (Anim := O.GetAnimationController[]):
                Anim.SetAnimation(array{Key(Half + High, One, 0.65, InterpolationTypes.EaseOut), Key(Half - High, One, 0.75, InterpolationTypes.EaseIn)}, ?Mode := animation_mode.OneShot)
                Anim.Play()
                Sleep(1.4)
            else:
                O.MoveTo(Land, IdentityRotation(), 1.4)
            Gone := Now() + 12.0
            var Taken:logic = false
            loop:
                for (P : Game.GetPlayspace().GetPlayers(), not Taken?, FC := P.GetFortCharacter[], FC.IsActive[]):
                    D := FC.GetTransform().Translation - Land
                    if (Flat(D) < 170.0, Abs(D.Z) < 250.0):
                        set Taken = true
                        if (Game.MiniGrab.TeleportTo[Land, IdentityRotation()]) {}
                        Game.MiniGrab.Play()
                        spawn{ SlapSplat(P, FromVector3(Land), ?Tint := BossTint, ?Size := 1.6) }
                        Game.PayCash(P, MiniPay(), "MINI UNIVERSE")
                if (Taken? or Now() > Gone) then break
                Sleep(0.1)
            O.Hide()
            set Out.Busy = false

    # zaiyh 2026-12-24: $500 to $10,000, usually around $2,000, $10,000 rare. The same for everyone (it was 15 s of your income, no limit).
    MiniPay():float =
        Roll := GetRandomInt(1, 100)
        if (Roll <= 5) then 10000.0
        else if (Roll <= 10) then GetRandomInt(60, 99) * 100.0
        else if (Roll <= 25) then GetRandomInt(26, 59) * 100.0
        else if (Roll <= 40) then GetRandomInt(5, 14) * 100.0
        else GetRandomInt(15, 25) * 100.0

    Take():?show_prop =
        var Got:?show_prop = false
        for (O : Orbs, not Got?, not O.Busy?) do set Got = option{O}
        if (O := Got?) then set O.Busy = true
        Got

    # ---------- the end ----------
    Beaten(Body:creative_prop)<suspends>:void =
        set Tip = "YOU BEAT SPIRAL LORD!"
        Game.BossRoar.Play()
        Dying := Put(Game.BossFall, Stand())
        Sleep(0.05)
        Body.Dispose()
        Sleep(1.9)
        spawn{ Shock(false) }          # his knees hit the ground
        Throw(6)
        Sleep(1.9)
        if (D := Dying?) then D.Dispose()
        var Top:float = 0.0
        for (P -> Hit : Dealt) do set Top = Max(Top, Hit)
        for (P -> Hit : Dealt, P.IsActive[]):
            First := if (Hit >= Top) then 2.0 else 1.0
            Game.PayCash(P, Max(1000.0, Game.RateOf(P) * 120.0) * (1.0 + 2.0 * Hit / Full) * First, if (First > 1.0) then "SPIRAL LORD IS DOWN! TOP SLAPPER x2" else "SPIRAL LORD IS DOWN!")
            spawn{ Game.BossDrop(P) }
        spawn{ Game.ForceBelt(if (GetRandomInt(1, 4) = 1) then 7 else 6) }   # Secret, 1 in 4 Extraordinary
        Sleep(2.0)

    Escape(Body:creative_prop, Home:transform)<suspends>:void =
        set Tip = "HE GOT AWAY!"
        Out := Put(Game.BossEnter, Stand())
        Sleep(0.05)
        Body.Dispose()
        if (O := Out?):
            Leap(O, Stand(), Home)
            Sleep(4.9)
            Game.BossStatue.Show()
            Sleep(0.1)
            O.Dispose()
        for (P -> Hit : Dealt, P.IsActive[]) do Game.PayCash(P, Max(250.0, Game.RateOf(P) * 30.0), "Spiral Lord got away. For your slaps:")

    # Health bar and tip on every screen.
    Bar()<suspends>:void =
        var Beat:int = 0
        var Said:string = ""
        loop:
            Want := if (Up? or Hp > 0.0) then Hp / Full else if (Tip = "HE'S COMING OVER THE WALL!") then 1.0 else 0.0
            Was := Shown
            set Shown += (Want - Shown) * 0.4
            if (Abs(Shown - Was) > 0.001 or Tip <> Said or Mod[Beat, 10] = 0):
                set Said = Tip
                for (P -> W : Game.Huds):
                    set W.BossOn = true
                    set W.BossHp = Shown
                    set W.BossText = MakeMsg(Tip)
            set Beat += 1
            Sleep(0.1)
            if (not Game.BossLive?) then break
        for (P -> W : Game.Huds) do set W.BossOn = false
        set Hp = 0.0
