# BEAST TRAIN, the whole game. Station lobby -> tunnel ride (cutscene) -> stop -> ride -> ... -> results -> lobby.
# At a stop: get off, pick up seeds, bring them to the hopper, be inside the train when the clock runs out.
# Rules are zaiyh's (game-design/beast-game/HANDOFF.md in the vault). Built from Saved/bt/game.verse.in by build_game.py.
using { /Fortnite.com/Devices }
using { /Fortnite.com/Characters }
using { /Fortnite.com/Input }
using { /Fortnite.com/Playspaces }
using { /Fortnite.com/UI }
using { /Verse.org/Input }
using { /Verse.org/Random }
using { /Verse.org/Simulation }
using { /Verse.org/Simulation/Tags }
using { /Verse.org/SceneGraph }
using { /Verse.org/SceneGraph/KeyframedMovement }
using { /Verse.org/SpatialMath }
using { /UnrealEngine.com/BasicShapes }

# Saved per player between sessions
var BTSeeds<internal>:weak_map(player, int) = map{}

# Tags put on devices in the level, so the code finds them without hand-made links.
start_button_tag := class(tag){}
ride_camera_tag := class(tag){}
hide_camera_tag := class(tag){}
view_button_tag := class(tag){}
first_person_tag := class(tag){}
flash_granter_tag := class(tag){}
stop_light_tag := class(tag){}

# What the beast is doing.
beast_mood := enum{Wander, Investigate, Chase, Search, Lured}

# One player during one run.
bt_runner := class:
    var Speed:float = 0.0
    var LastAt:?vector3 = false
    # Right after a teleport the game reports a speed spike: not noise.
    var DeafUntil:float = 0.0
    var JumpedAt:float = -100.0
    # Seeds in hand, seeds put in the hopper this run, bottles in hand.
    var Carry:int = 0
    var Seeds:int = 0
    var Bottles:int = 0
    # Caught and waiting for a friend, or out for the whole stop (missed the train).
    var Held:logic = false
    var SitsOut:logic = false
    var CaughtInRun:logic = false
    var CaughtInStop:logic = false
    var Stops:int = 0
    var AchAtStart:int = 0
    # Hiding: index into the stop's Hides (-1 = not hiding); the keep-quiet prompt start (-1 = none) and the next one.
    var HideAt:int = -1
    var QuietFrom:float = -1.0
    var QuietNext:float = 0.0
    var HidSince:float = 0.0
    # Where he has been standing and since when: 25 s in one spot (not hiding) and the beast comes to look.
    var CampAt:vector3 = vector3{}
    var CampSince:float = 0.0
    # First person view (lobby button), on by default.
    var FirstPerson:logic = true

# A seed or a bottle lying at a stop.
bt_pickup := class<unique>:
    Root:entity
    Spot:vector3
    IsSeed:logic

# Fortnite's own interact prompt (E) on a seed or bottle, and on a locker or table.
bt_pickup_use := class:
    Dev:train_test_device
    K:bt_pickup
    OnUse(A:agent):void = Dev.TakePickup(K, A)

bt_hide_use := class:
    Dev:train_test_device
    I:int
    OnUse(A:agent):void = Dev.UseHide(I, A)

train_test_device := class(creative_device):

    # --- Station (numbers from test/station.py; Verse Left = -UE y)
    LobbySpot:vector3 = vector3{Forward := -10950.0, Left := 0.0, Up := 220.0}
    DoorForward:float = -8704.0
    WallLeft:float = 1300.0
    BoardSeconds:int = 5
    var StartPressed:logic = false
    # --- Ride: the tunnel lies in the empty middle row of the island, travel direction = Forward
    RideAt:vector3 = vector3{Forward := 6000.0, Left := 0.0, Up := 0.0}
    RideSeconds:float = 15.0
    TunnelLength:float = 1024.0
    # --- A stop, relative to its centre (see stoplib.py: the train stands at -1850, players get off at -1150)
    TrainForward:float = -1850.0
    LandForward:float = -1150.0
    HopperForward:float = -1480.0
    HopperLeft:float = -330.0
    BeastStart:float = 4500.0      # maps are 3x since 2026-12-17: he starts deep in the map, 56 m from the train
    PlayMin:float = -1200.0
    PlayMax:float = 7400.0      # 3x maps (2026-12-17); was 2000, which kept his search spots near the train
    # --- Beast senses. Measured: crouch-walk 245 cm/s, run 547, mega sprint 775 (energy runs out).
    SprintCm:float = 660.0
    SlideCm:float = 380.0
    MovingCm:float = 60.0
    HearCm:float = 4000.0
    SeeCm:float = 2600.0
    SeeCrouchedCm:float = 1100.0
    LoudSeconds:float = 1.5
    CatchCm:float = 330.0
    BottleHearCm:float = 6000.0
    LureSeconds:float = 7.0
    ReviveSeconds:float = 30.0
    ReviveCm:float = 300.0
    PickCm:float = 170.0
    # --- Hiding (lockers and tables). Press E at one: you are inside (view from a camera in it); while he is close, click inside the green.
    # Your body waits invisible and frozen this high above the hiding place.
    ParkUp:float = 4000.0
    var HideCams:[]gameplay_camera_fixed_point_device = array{}
    # Which hide camera each player is looking through (index into HideCams, -1 = none).
    var CamOf:[player]int = map{}
    QuietCm:float = 1600.0
    # He remembers a noise from a hiding place this long; reaching it in time, he rips it open.
    NoisyFor:float = 12.0
    var QuietWindow:float = 1.5
    var Hides:[]tuple(float, float, float, float, float) = array{}
    var HideProps:[]entity = array{}
    var NoisyAt:[int]float = map{}
    # --- Set by the mode (ApplyMode)
    var Mode:int = 0
    var StopsToWin:int = 3
    var StopSeconds:float = 90.0
    var WalkCm:float = 160.0
    var ChaseCm:float = 420.0
    var GiveUpSeconds:float = 3.0
    var SoloLives:int = 2
    var SeedsNeeded:int = 3
    var StartBottles:int = 2
    # --- Run state
    var Runners:[player]bt_runner = map{}
    var Huds:[player]bt_hud = map{}
    var Heard:[player]logic = map{}
    var CurLap:int = 0
    var LivesLeft:int = 2
    # Lives for the next stop: one fewer after missing the train (solo).
    var LivesNext:int = 2
    var GameOver:logic = false
    var SeedsIn:int = 0
    # Seeds put in after the train was ready: bonus for the team, but every one makes him faster this stop.
    var Greed:int = 0
    # When each player last heard a heartbeat.
    var HeartAt:[player]float = map{}
    var ChasedThisStop:logic = false
    var Pickups:[]bt_pickup = array{}
    var Graces:float = 0.0
    var Cover:[]tuple(float, float, float, float, float) = array{}
    # The stop's route graph (walls, mazes, rooms) and the steps-to-goal count for each waypoint, worked out for NavTo.
    var Nav:[]tuple(float, float) = array{}
    var Links:[][]int = array{}
    var NavDist:[]int = array{}
    var NavTo:int = -1
    # Maps played last run go to the back of the line, so the next run starts somewhere new.
    var LastRun:[]int = array{}
    var FPCams:[]gameplay_camera_first_person_device = array{}
    var Flash:[]item_granter_device = array{}
    var Lights:[]customizable_light_device = array{}
    var ChaseFrom:float = 0.0
    var NextDark:float = 0.0
    CampSeconds:float = 25.0
    # Walking (not crouched, not sprinting) is heard this close, through walls: he comes to look, he does not chase.
    StepHearCm:float = 1200.0
    # --- Beast state
    var Mood:beast_mood = beast_mood.Wander
    var MoodSince:float = 0.0
    var Goal:vector3 = vector3{}
    var Prey:?player = false
    var LastSeen:float = 0.0
    var BeastAt:vector3 = vector3{}
    var InStop:logic = false
    # Test aid: extra lines in the log. Turn off before publishing.
    DebugLogs:logic = true
    @editable CaughtMusic:audio_player_device = audio_player_device{}

    V(F:float, L:float, U:float)<computes>:vector3 = vector3{Forward := F, Left := L, Up := U}
    OnOff(L:logic)<computes>:string = if (L?) then "on" else "off"
    Now()<transacts>:float = GetSimulationElapsedTime()
    Players()<transacts>:[]player = GetPlayspace().GetPlayers()
    Solo()<transacts><decides>:void = Players().Length = 1

    Flat(A:vector3, B:vector3)<reads>:float =
        DF := A.Forward - B.Forward
        DL := A.Left - B.Left
        Sqrt(DF * DF + DL * DL)

    Runner(P:player)<transacts>:bt_runner =
        if (R := Runners[P]):
            R
        else:
            Made := bt_runner{}
            if (set Runners[P] = Made) {}
            Made

    Spot(P:player)<transacts><decides>:vector3 =
        C := P.GetFortCharacter[]
        Body := C.GetEntity[]
        Body.GetGlobalTransform().Translation

    OnBegin<override>()<suspends>:void =
        if (Sim := GetSimulationEntity[]):
            Print("BT|START stops={BTStops.Length}")
            for (P : Players()):
                AddPlayer(P)
            GetPlayspace().PlayerAddedEvent().Subscribe(AddPlayer)
            SetUpSound()
            set HideCams = for (O : GetCreativeObjectsWithTag(hide_camera_tag{}), C := gameplay_camera_fixed_point_device[O]) do C
            Print("BT|HIDECAMS found={HideCams.Length}")
            set FPCams = for (O : GetCreativeObjectsWithTag(first_person_tag{}), C := gameplay_camera_first_person_device[O]) do C
            set Flash = for (O : GetCreativeObjectsWithTag(flash_granter_tag{}), G := item_granter_device[O]) do G
            set Lights = for (O : GetCreativeObjectsWithTag(stop_light_tag{}), L := customizable_light_device[O]) do L
            Print("BT|VIEW fpcams={FPCams.Length} flash={Flash.Length} lights={Lights.Length}")
            ListenStart()
            ListenView()
            BuildTunnel(Sim)
            loop:
                Lobby()
                RunGame(Sim)
                Results()
        else:
            Print("BT|FAIL no simulation entity")

    # Once per player: screens, Fortnite's own HUD parts we don't use off, jump and throw listeners.
    AddPlayer(P:player):void =
        GetHud(P)
        Runner(P)
        GetPlayspace().GetHUDController().HideElementsForPlayer(P, array{creative_hud_identifier_build_menu{}, creative_hud_identifier_crafting_resources{}, creative_hud_identifier_mimimap{}, creative_hud_identifier_equipped_item{}, creative_hud_identifier_elimination_counter{}, creative_hud_identifier_map_prompts{}})
        if (Keys := GetPlayerInput[P]):
            Keys.AddInputMapping(Character.RangedWeaponMapping)
            Keys.GetInputEvents(Character.WeaponPrimary).TriggerActivationEvent.Subscribe(OnThrow)
            Keys.GetInputEvents(Character.Interact).TriggerActivationEvent.Subscribe(OnInteract)
        else:
            Print("BT|FAIL no player input")
        spawn{ HookCharacter(P) }
        Print("BT|JOIN players={Players().Length}")

    HookCharacter(P:player)<suspends>:void =
        loop:
            if (C := P.GetFortCharacter[]):
                C.JumpedEvent().Subscribe(OnJumped)
                break
            Sleep(0.5)

    OnJumped(C:fort_character):void =
        if (A := C.GetAgent[], P := player[A]):
            set Runner(P).JumpedAt = Now()

    # ------------------------------------------------------------------ run
    RunGame(Sim:entity)<suspends>:void =
        set GameOver = false
        for (P : Players()):
            R := Runner(P)
            set R.Carry = 0
            set R.Seeds = 0
            set R.Bottles = StartBottles
            set R.Stops = 0
            set R.CaughtInRun = false
            set R.SitsOut = false
            set R.AchAtStart = GetProfile(P).Unlocked.Length
            FPOn(P)
            GiveFlashlight(P)
        Order := PickStops()
        set LivesNext = SoloLives
        var Lap:int = 0
        loop:
            set Lap += 1
            set CurLap = Lap
            set LivesLeft = LivesNext
            set LivesNext = SoloLives
            if (K := Mod[Lap - 1, Order.Length], N := Order[K], S := BTStops[N]):
                Ride(Sim, S)
                RunStop(Sim, S)
            else:
                Print("BT|FAIL no stop data")
                set GameOver = true
            if (GameOver?):
                break
            StopDone()
            if (Lap >= StopsToWin):
                Print("BT|WIN stops={Lap}")
                break

    # Every map in a random order, never the same one twice in a run; last run's maps go to the back.
    # His nest (the last stop) is only ever the finale on Hard.
    PickStops()<transacts>:[]int =
        N := BTStops.Length
        Fresh := Shuffle(for (I := 0..N - 2, not Played[I]) do I)
        Old := Shuffle(for (I := 0..N - 2, Played[I]) do I)
        Mixed := Fresh + Old
        Want := if (Mode = 3) then StopsToWin - 1 else StopsToWin
        Line := (for (I -> K : Mixed, I < Want) do K) + (if (Mode = 3, N > 1) then array{N - 1} else array{})
        set LastRun = Line
        Print("BT|ORDER {Line.Length} stops")
        Line

    Played(I:int)<transacts><decides>:void =
        (for (K : LastRun, K = I) do K).Length > 0

    # --- First person and the flashlight
    ListenView():void =
        for (O : GetCreativeObjectsWithTag(view_button_tag{}), B := button_device[O]):
            B.SetInteractionText(BTMsg("FIRST PERSON  ON / OFF"))
            B.InteractedWithEvent.Subscribe(OnView)
            Print("BT|VIEW button found")

    OnView(Who:agent):void =
        if (P := player[Who]):
            R := Runner(P)
            set R.FirstPerson = if (R.FirstPerson?) then false else true
            if (R.FirstPerson?) then FPOn(P) else FPOff(P)
            spawn{ GetHud(P).ShowToast(if (R.FirstPerson?) then "FIRST PERSON ON" else "FIRST PERSON OFF") }

    FPOn(P:player):void =
        if (Runner(P).FirstPerson?):
            for (C : FPCams):
                C.AddTo(P)

    FPOff(P:player):void =
        for (C : FPCams):
            C.RemoveFrom(P)

    GiveFlashlight(P:player):void =
        for (G : Flash):
            G.GrantItem(P)

    # Long chases cut the lights: the longer he has been after you, the likelier.
    Blackout()<suspends>:void =
        Print("BT|BLACKOUT")
        for (I := 0..5):
            for (L : Lights):
                if (Mod[I, 2] = 0) then L.TurnOff() else L.TurnOn()
            Sleep(0.12)
        for (L : Lights):
            L.TurnOff()
        Sleep(6.0)
        for (L : Lights):
            L.TurnOn()

    StopDone():void =
        for (P : Players()):
            R := Runner(P)
            if (not R.SitsOut?, not R.Held?):
                set R.Stops += 1
                Unlock(P, "first_stop")
                if (not R.CaughtInStop?, not ChasedThisStop?):
                    Unlock(P, "quiet")

    Place(P:player, Where:vector3, YawDeg:float):void =
        R := Runner(P)
        set R.DeafUntil = Now() + 1.0
        set R.LastAt = false
        set R.Speed = 0.0
        set R.CampAt = Where
        set R.CampSince = Now()
        if (C := P.GetFortCharacter[]):
            if (not C.TeleportTo[Where, MakeRotationFromYawPitchRollDegrees(YawDeg, 0.0, 0.0)]):
                Print("BT|TELEPORT FAILED")

    Freeze(P:player, On:logic):void =
        if (C := P.GetFortCharacter[]):
            if (On?):
                C.PutInStasis(stasis_args{AllowTurning := true, AllowFalling := true, AllowEmotes := true})
            else:
                C.ReleaseFromStasis()

    # ------------------------------------------------------------------ ride (cutscene)
    # Tunnel sections slide back by exactly one length and repeat, so a standing train looks like it is racing.
    BuildTunnel(Sim:entity):void =
        Mover := entity{}
        Sim.AddEntities(array{Mover})
        Slide := keyframed_movement_component{Entity := Mover}
        Mover.AddComponents(array{transform_component{Entity := Mover}, Slide})
        Mover.SetGlobalTransform(transform{Translation := RideAt, Rotation := IdentityRotation(), Scale := V(1.0, 1.0, 1.0)})
        for (I := -5..5):
            E := entity{}
            Mover.AddEntities(array{E})
            E.AddComponents(array{transform_component{Entity := E}, Train.SM_Train_Tunnel{Entity := E}})
            E.SetLocalTransform(transform{Translation := V(I * TunnelLength, 0.0, 0.0), Rotation := IdentityRotation(), Scale := V(1.0, 1.0, 1.0)})
        Step := keyframed_movement_delta{Transform := transform{Translation := V(-TunnelLength, 0.0, 0.0), Rotation := IdentityRotation(), Scale := V(0.0, 0.0, 0.0)}, Duration := 0.62, Easing := linear_easing_function{}}
        Slide.SetKeyframes(array{Step}, loop_keyframed_movement_playback_mode{})
        Slide.Play()

    # The beast runs after the train: camera on him first, then back in the car, and he lunges at the balcony.
    Ride(Sim:entity, S:stop_data)<suspends>:void =
        Print("BT|RIDE lap={CurLap} next={S.Name}")
        Cams := for (O : GetCreativeObjectsWithTag(ride_camera_tag{}), C := gameplay_camera_fixed_point_device[O]) do C
        for (I -> P : Players()):
            Side := if (Mod[I, 2] = 0) then 30.0 else -30.0
            Place(P, RideAt + V(-250.0 + I * 110.0, Side, 230.0), 180.0)
            Freeze(P, true)
            H := GetHud(P)
            H.ShowGame(false)
            H.Cinema(true, "HE IS COMING AFTER US...")
            FPOff(P)
            for (C : Cams):
                C.AddTo(P)
        Music("suspense", false)
        Music("train", true)
        Music("chase", true)
        G := MakeWalkerGiant(Sim, RideAt + V(-4200.0, 0.0, 0.0))
        set G.Run = 1.0
        set G.WantRun = 1.0
        Sfx("scream", G.Pos)
        T0 := Now()
        var Prev:float = T0
        var Switched:logic = false
        var Screamed:logic = false
        loop:
            Sleep(0.0)
            T := Now() - T0
            Dt := Now() - Prev
            set Prev = Now()
            if (T >= RideSeconds):
                break
            # Gap to the car's middle: closes in, falls back, then one big lunge at the end.
            Gap := if (T < 7.0) then 4200.0 - 320.0 * T else if (T < 10.5) then 1960.0 + 260.0 * Sin((T - 7.0) * 1.8) else Max(1960.0 - 520.0 * (T - 10.5), 1120.0)
            set G.Pos = RideAt + V(-Gap, 60.0 * Sin(T * 1.3), 0.0)
            G.Pose(900.0 * Dt, Dt)
            if (T > 7.5, not Switched?):
                set Switched = true
                for (P : Players()):
                    for (C : Cams):
                        C.RemoveFrom(P)
                    FPOn(P)
                    GetHud(P).Cinema(true, "NEXT STOP: {S.Name}")
            if (T > 11.5, not Screamed?):
                set Screamed = true
                Sfx("scream", G.Pos)
        G.Remove()
        Music("train", false)
        Music("chase", false)
        for (P : Players()):
            Freeze(P, false)
            GetHud(P).Cinema(false, "")

    # ------------------------------------------------------------------ stop
    AtStop(S:stop_data, F:float, L:float, U:float)<computes>:vector3 = V(S.Centre(0) + F, S.Centre(1) + L, U)

    RunStop(Sim:entity, S:stop_data)<suspends>:void =
        set Cover = S.Cover
        set Nav = S.Nav
        set Links = S.Links
        set NavTo = -1
        set SeedsIn = 0
        set Greed = 0
        set ChasedThisStop = false
        set Pickups = array{}
        set Hides = S.Hides
        set NoisyAt = map{}
        for (H : Hides):
            AddHideProp(Sim, H)
        Extra := Max(Players().Length - 1, 0)
        Need := SeedsNeeded + Extra
        for (I -> Q : Shuffle(S.Seeds)):
            if (I < Need + 4):
                DropPickup(Sim, V(Q(0), Q(1), 0.0), true)
        for (I -> Q : Shuffle(S.Bottles)):
            if (I < 3 + Extra):
                DropPickup(Sim, V(Q(0), Q(1), 0.0), false)
        for (I -> P : Players()):
            R := Runner(P)
            set R.Carry = 0
            set R.HideAt = -1
            set R.QuietFrom = -1.0
            set R.Held = R.SitsOut
            set R.CaughtInStop = false
            Place(P, if (R.SitsOut?) then AtStop(S, TrainForward, I * 90.0, 230.0) else AtStop(S, LandForward, -225.0 + I * 150.0, 120.0), 0.0)
            H := GetHud(P)
            H.ShowGame(true)
            spawn{ H.ShowToast(if (R.SitsOut?) then "You missed the train. You sit this stop out!" else "{S.Name}\nBring {Need} seeds to the train. Stay quiet.") }
        G := MakeWalkerGiant(Sim, AtStop(S, BeastStart, 0.0, 0.0))
        set G.Yaw = 180.0
        set BeastAt = G.Pos
        set Prey = false
        SetMood(beast_mood.Wander, AtStop(S, 400.0, 0.0, 0.0))
        set Graces = Now() + 4.0
        Music("suspense", true)
        SfxAll("whistle")
        Print("BT|STOP lap={CurLap} name={S.Name} need={Need} seconds={StopSeconds}")
        set InStop = true
        StopLoop(Sim, S, G, Need)
        set InStop = false
        G.Remove()
        for (K : Pickups):
            K.Root.RemoveFromParent()
        set Pickups = array{}
        for (P : Players(), R := Runner(P), R.HideAt >= 0):
            LeaveHide(P, R)
        for (E : HideProps):
            E.RemoveFromParent()
        set HideProps = array{}
        Music("suspense", false)
        Music("chase", false)
        for (P : Players()):
            Freeze(P, false)
            GetHud(P).SetEye(0, "")
            set Runner(P).SitsOut = false
        if (not GameOver?):
            LeaveBehind(S)

    # Everyone who is not in the car when it leaves: jump scare, a life gone, out for the next stop (solo: one life fewer).
    LeaveBehind(S:stop_data)<suspends>:void =
        Missed := for (P : Players(), not Runner(P).Held?, not Aboard[P, S]) do P
        if (Missed.Length > 0):
            Print("BT|MISSED players={Missed.Length}")
            for (P : Missed):
                R := Runner(P)
                set R.CaughtInRun = true
                set R.CaughtInStop = true
                spawn{ Scare(P) }
            Sleep(1.6)
            if (Solo[]):
                set LivesNext = LivesLeft - 1
                if (LivesNext <= 0):
                    EndRun("missed_train")
            else if (Missed.Length = Players().Length):
                EndRun("all_missed")
            else:
                for (P : Missed):
                    set Runner(P).SitsOut = true

    Aboard(P:player, S:stop_data)<transacts><decides>:void =
        Here := Spot[P]
        Abs(Here.Forward - S.Centre(0) - TrainForward) < 215.0
        Abs(Here.Left - S.Centre(1)) < 760.0

    StopLoop(Sim:entity, S:stop_data, G:walker_giant, Need:int)<suspends>:void =
        T0 := Now()
        var Prev:float = T0
        var Think:float = 0.0
        var Ticks:int = 0
        var StepsHeard:int = 0
        var Warned:logic = false
        var Frenzy:logic = false
        loop:
            Sleep(0.0)
            if (GameOver?):
                break
            Dt := Now() - Prev
            set Prev = Now()
            TimeLeft := StopSeconds - (Now() - T0)
            for (P : Players()):
                Track(P, Dt)
            set Think += Dt
            if (Think >= 0.1):
                set Think = 0.0
                set Ticks += 1
                PickUp(S, Need)
                Heartbeat(G)
                Quiet(Sim, S, G, Frenzy)
                Full := if (SeedsIn >= Need) then true else false
                # Out of time without the seeds: the train can't leave and he knows exactly where you are.
                if (TimeLeft <= 0.0, not Full?, not Frenzy?):
                    set Frenzy = true
                    Print("BT|FRENZY seeds={SeedsIn} need={Need}")
                    for (H : Huds):
                        spawn{ H.ShowToast("NO SEEDS, NO TRAIN!\nHe knows where you are. Get those seeds!") }
                Decide(S, G, Frenzy)
                if (TimeLeft <= 10.0, not Warned?, Full?):
                    set Warned = true
                    SfxAll("whistle")
                    for (H : Huds):
                        spawn{ H.ShowToast("TRAIN LEAVES IN 10 SECONDS!") }
                Free := for (P : Players(), not Runner(P).Held?) do P
                Inside := for (P : Free, Aboard[P, S]) do P
                if (Full?):
                    if (TimeLeft <= 0.0):
                        break
                    if (Free.Length > 0, Inside.Length = Free.Length):
                        Print("BT|EARLY everyone aboard, {TimeLeft} s left")
                        break
                if (Mod[Ticks, 2] = 0):
                    Draw(S, TimeLeft, Need, Frenzy)
                if (DebugLogs?, Mod[Ticks, 20] = 0):
                    Print("BT|MOOD {MoodName()} at={G.Pos.Forward},{G.Pos.Left} left_s={TimeLeft} seeds={SeedsIn}/{Need}")
                Catch(Sim, S, G)
            Fast := if (Mood = beast_mood.Chase or Mood = beast_mood.Lured or Frenzy?) then true else false
            set G.WantRun = if (Fast?) then 1.0 else 0.0
            Angry := Min(1.0 + Greed * 0.07, 1.35)
            Pace := Angry * (if (Fast?) then ChaseCm else if (Mood = beast_mood.Wander) then WalkCm else (WalkCm + ChaseCm) / 2.0)
            set G.Hidden = if (Shown[G]) then false else true
            G.Step(Around(G.Pos, Route(G.Pos, Goal)), Pace, Dt)
            set BeastAt = G.Pos
            if (G.Steps <> StepsHeard):
                set StepsHeard = G.Steps
                Sfx("step", G.Pos)

    # Speed of one player, smoothed; a jump of over 3 m in one frame is a teleport, not movement.
    Track(P:player, Dt:float):void =
        R := Runner(P)
        if (Here := Spot[P]):
            if (Old := R.LastAt?, D := Flat(Here, Old), D < 300.0, Dt > 0.0):
                set R.Speed = R.Speed * 0.85 + (D / Dt) * 0.15
            set R.LastAt = option{Here}

    # Loud = mega sprint, a jump or a slide. Regular running is always quiet (zaiyh).
    IsLoud(P:player, R:bt_runner)<transacts><decides>:void =
        Now() >= R.DeafUntil
        (Now() - R.JumpedAt < LoudSeconds) or R.Speed > SprintCm or IsSliding[P, R]

    # A slide = crouched but faster than a crouch-walk can go.
    IsSliding(P:player, R:bt_runner)<transacts><decides>:void =
        C := P.GetFortCharacter[]
        C.IsCrouching[]
        R.Speed > SlideCm

    # ------------------------------------------------------------------ beast brain
    MoodName():string =
        case (Mood):
            beast_mood.Wander => "wander"
            beast_mood.Investigate => "investigate"
            beast_mood.Chase => "chase"
            beast_mood.Search => "search"
            beast_mood.Lured => "lured"

    SetMood(M:beast_mood, To:vector3):void =
        Was := Mood
        set Mood = M
        set MoodSince = Now()
        set Goal = To
        if (M <> Was):
            Print("BT|BEAST {MoodName()}")

    CalmMusic():void =
        Music("chase", false)
        Music("suspense", true)

    # Ten times a second: what does he hear and see, and what does he do about it.
    Decide(S:stop_data, G:walker_giant, Frenzy:logic):void =
        var Seen:?player = false
        var SeenAt:vector3 = G.Pos
        var SeenD:float = 1000000.0
        var Noise:?vector3 = false
        var NoiseD:float = HearCm
        for (P : Players(), R := Runner(P), not R.Held?, R.HideAt < 0, Here := Spot[P]):
            D := Flat(Here, G.Pos)
            Inside := if (Aboard[P, S]) then true else false
            Loud := if (IsLoud[P, R], D < HearCm) then true else false
            if (set Heard[P] = Loud) {}
            if (Loud?, D < NoiseD):
                set Noise = option{Here}
                set NoiseD = D
            if (Flat(Here, R.CampAt) > 600.0):
                set R.CampAt = Here
                set R.CampSince = Now()
            WalkCrouched := if (C := P.GetFortCharacter[], C.IsCrouching[]) then true else false
            if (not Loud?, not WalkCrouched?, not Inside?, Now() >= R.DeafUntil, R.Speed > MovingCm, D < StepHearCm, D < NoiseD, Mood <> beast_mood.Chase):
                set Noise = option{Here}
                set NoiseD = D
            # Sight. Not chasing: only moving players in front of him, nearer when they crouch. Chasing: standing still no longer helps.
            Hunted := if (Mood = beast_mood.Chase, Who := Prey?, Who = P) then true else false
            Crouched := if (C := P.GetFortCharacter[], C.IsCrouching[]) then true else false
            Reach := if (Hunted?) then SeeCm * 1.5 else if (Crouched?) then SeeCrouchedCm else SeeCm
            Noticed := if (Hunted?) then true else if (R.Speed > MovingCm, InFront[G, Here]) then true else false
            Clear := if (Blocked[G.Pos, Here]) then false else true
            Visible := if (Frenzy?) then true else if (Noticed?, Clear?, D < Reach, not Inside?) then true else false
            if (Visible?, D < SeenD):
                set Seen = option{P}
                set SeenAt = Here
                set SeenD = D
        Since := Now() - MoodSince
        # A bottle holds him for a few seconds whatever else happens.
        Busy := if (Mood = beast_mood.Lured, Since < LureSeconds) then true else false
        Arrived := if (Flat(G.Pos, Goal) < 260.0) then true else false
        if (Busy?) {}
        else if (P := Seen?):
            set LastSeen = Now()
            set Prey = option{P}
            if (Mood <> beast_mood.Chase):
                SetMood(beast_mood.Chase, SeenAt)
                set ChasedThisStop = true
                set ChaseFrom = Now()
                Sfx("scream", G.Pos)
                Music("suspense", false)
                Music("chase", true)
            set Goal = SeenAt
            if (Mood = beast_mood.Chase, Now() > NextDark, Lights.Length > 0, GetRandomFloat(0.0, 1.0) < Min((Now() - ChaseFrom - 8.0) / 400.0, 0.04)):
                set NextDark = Now() + 30.0
                spawn{ Blackout() }
        else if (Mood = beast_mood.Chase):
            # Lost sight: a noise still gives you away, otherwise he gives up after a while.
            if (To := Noise?):
                set LastSeen = Now()
                set Goal = To
            else if (Now() - LastSeen > GiveUpSeconds):
                SetMood(beast_mood.Search, Goal)
                CalmMusic()
        else if (To := Noise?):
            if (Mood <> beast_mood.Investigate):
                Sfx("growl", G.Pos)
                SetMood(beast_mood.Investigate, To)
            set Goal = To
        else if (Mood = beast_mood.Lured):
            SetMood(beast_mood.Search, Prowl(S, G.Pos))
        else if (Mood = beast_mood.Investigate):
            if (Arrived? or Since > 9.0):
                SetMood(beast_mood.Search, Prowl(S, G.Pos))
        else if (Mood = beast_mood.Search):
            if (Since > 8.0):
                SetMood(beast_mood.Wander, NextSpot(S, G.Pos))
            else if (Arrived?):
                set Goal = Prowl(S, G.Pos)
        else if (Arrived? or Since > 14.0):
            SetMood(beast_mood.Wander, NextSpot(S, G.Pos))
            if (GetRandomInt(0, 1) = 0):
                Sfx("breath", G.Pos)

    # In the 130 degrees in front of him, or right next to him.
    InFront(G:walker_giant, Here:vector3)<transacts><decides>:void =
        DF := Here.Forward - G.Pos.Forward
        DL := Here.Left - G.Pos.Left
        D := Sqrt(DF * DF + DL * DL)
        Face := V(1.0, 0.0, 0.0) * MakeRotationFromYawPitchRollDegrees(G.Yaw, 0.0, 0.0)
        D < 450.0 or (DF * Face.Forward + DL * Face.Left) > 0.42 * D

    # Wandering: seed spots, and every third time one near a player, so he never disappears for long.
    NextSpot(S:stop_data, From:vector3):vector3 =
        for (P : Players(), R := Runner(P), not R.Held?, R.HideAt < 0, not Aboard[P, S], Now() - R.CampSince > CampSeconds, Here := Spot[P]):
            set R.CampSince = Now()
            Print("BT|CAMP found")
            return V(Here.Forward, Here.Left, 0.0)
        var Near:?vector3 = false
        if (GetRandomInt(0, 2) = 0, Who := Shuffle(Players())[0], Here := Spot[Who]):
            set Near = option{Here}
        var Best:float = 1000000.0
        var Pick:vector3 = From
        for (Q : S.Seeds):
            To := V(Q(0), Q(1), 0.0)
            D := if (N := Near?) then Flat(To, N) else GetRandomFloat(0.0, 1000.0)
            if (Flat(To, From) > 600.0, D < Best):
                set Best = D
                set Pick = To
        Pick

    NearSpot(S:stop_data, From:vector3, R:float):vector3 =
        F := Clamp(From.Forward + GetRandomFloat(-R, R), S.Centre(0) + PlayMin, S.Centre(0) + PlayMax)
        L := Clamp(From.Left + GetRandomFloat(-R, R), S.Centre(1) - PlayMax, S.Centre(1) + PlayMax)
        V(F, L, 0.0)

    # Where the line A-B first enters a box grown by Grow (0..1 along the line). Fails when it misses.
    HitBox(A:vector3, B:vector3, Box:tuple(float, float, float, float, float), Grow:float)<transacts><decides>:float =
        DF := B.Forward - A.Forward
        DL := B.Left - A.Left
        IF := if (Abs(DF) < 0.01) then 100.0 else 1.0 / DF
        IL := if (Abs(DL) < 0.01) then 100.0 else 1.0 / DL
        F1 := (Box(0) - Box(2) - Grow - A.Forward) * IF
        F2 := (Box(0) + Box(2) + Grow - A.Forward) * IF
        L1 := (Box(1) - Box(3) - Grow - A.Left) * IL
        L2 := (Box(1) + Box(3) + Grow - A.Left) * IL
        Enter := Max(Min(F1, F2), Min(L1, L2))
        Leave := Min(Max(F1, F2), Max(L1, L2))
        Enter <= Leave
        Leave > 0.0
        Enter < 1.0
        Enter

    # Something solid between him and you.
    Blocked(A:vector3, B:vector3)<transacts><decides>:void =
        Hits := for (Box : Cover, HitBox[A, B, Box, 0.0]) do 1
        Hits.Length > 0

    # A wall taller than 2.5 m between the two points.
    Walled(A:vector3, B:vector3)<transacts><decides>:void =
        Hits := for (Box : Cover, Box(4) > 250.0, HitBox[A, B, Box, 60.0]) do 1
        Hits.Length > 0

    NavAt(I:int)<transacts>:vector3 =
        if (N := Nav[I]) then V(N(0), N(1), 0.0) else V(0.0, 0.0, 0.0)

    NearNode(P:vector3)<transacts>:int =
        var Best:int = -1
        var BestD:float = 100000000.0
        for (I -> N : Nav, D := Flat(P, V(N(0), N(1), 0.0)), D < BestD):
            set Best = I
            set BestD = D
        Best

    # Steps from every waypoint to waypoint B (breadth first over Links); -1 = can't get there.
    NavFill(B:int)<transacts>:void =
        var D:[]int = for (I := 0..Nav.Length - 1) do -1
        if (set D[B] = 0) {}
        var Q:[]int = array{B}
        var H:int = 0
        loop:
            if (H >= Q.Length):
                break
            if (N := Q[H], Ls := Links[N], DN := D[N]):
                for (M : Ls, DM := D[M], DM < 0):
                    if (set D[M] = DN + 1) {}
                    set Q += array{M}
            set H += 1
        set NavDist = D
        set NavTo = B

    # Where to head next on the way to To: straight there when no wall is between, else the waypoint he can see
    # (within 16 m) that is fewest steps from To. Mazes and rooms would trap a beast that only steers round one box.
    Route(From:vector3, To:vector3)<transacts>:vector3 =
        if (Nav.Length = 0 or not Walled[From, To]):
            To
        else:
            B := NearNode(To)
            if (B <> NavTo):
                NavFill(B)
            if (Flat(From, NavAt(B)) < 300.0):
                To
            else:
                var Best:int = -1
                var BestD:int = 1000000
                var BestF:float = 100000000.0
                for (I -> N : Nav, P := V(N(0), N(1), 0.0), F := Flat(From, P), F < 1600.0, F > 150.0, DI := NavDist[I], DI >= 0, not Walled[From, P]):
                    if (DI < BestD or (DI = BestD and F < BestF)):
                        set Best = I
                        set BestD = DI
                        set BestF = F
                if (Best >= 0) then NavAt(Best) else NavAt(NearNode(From))

    # He steps over low things but walks around anything taller than 2.5 m: aims for the best corner of the first one in the way.
    Around(From:vector3, To:vector3)<transacts>:vector3 =
        Grow := 150.0
        var First:float = 2.0
        var Aim:vector3 = To
        for (Box : Cover, Box(4) > 250.0, T := HitBox[From, To, Box, Grow], T > 0.0, T < First):
            # Not when the target itself is in the box's margin: then he goes as close as he can.
            if (Abs(To.Forward - Box(0)) > Box(2) + Grow or Abs(To.Left - Box(1)) > Box(3) + Grow):
                set First = T
                var Best:float = 10000000.0
                for (SF : array{-1.0, 1.0}, SL : array{-1.0, 1.0}):
                    Corner := V(Box(0) + SF * (Box(2) + Grow + 40.0), Box(1) + SL * (Box(3) + Grow + 40.0), 0.0)
                    Through := if (HitBox[From, Corner, Box, Grow - 10.0]) then 3000.0 else 0.0
                    D := Flat(From, Corner) + Flat(Corner, To) + Through
                    if (D < Best):
                        set Best = D
                        set Aim = Corner
        Aim

    # A bottle broke: whatever he was doing, he runs there.
    Lure(To:vector3):void =
        if (InStop?, Flat(To, BeastAt) < BottleHearCm):
            if (Mood = beast_mood.Chase):
                CalmMusic()
            set Prey = false
            SetMood(beast_mood.Lured, V(To.Forward, To.Left, 0.0))
            Sfx("growl", BeastAt)

    # ------------------------------------------------------------------ caught
    Catch(Sim:entity, S:stop_data, G:walker_giant):void =
        if (Now() >= Graces):
            Near := for (P : Players(), not Runner(P).Held?, Runner(P).HideAt < 0, Here := Spot[P], Flat(Here, G.Pos) <= CatchCm, not Aboard[P, S]) do P
            if (P := Near[0]):
                CatchPlayer(Sim, S, G, P)

    CatchPlayer(Sim:entity, S:stop_data, G:walker_giant, P:player):void =
        if (Here := Spot[P]):
                R := Runner(P)
                Print("BT|CAUGHT mood={MoodName()} speed={R.Speed}")
                set R.CaughtInRun = true
                set R.CaughtInStop = true
                # You drop half of what you carry (rounded in your favour), where it happened.
                Lost := if (Half := Quotient[R.Carry, 2]) then Half else 0
                for (I := 1..Lost):
                    DropPickup(Sim, V(Here.Forward + GetRandomFloat(-220.0, 220.0), Here.Left + GetRandomFloat(-220.0, 220.0), 0.0), true)
                set R.Carry -= Lost
                set R.Held = true
                spawn{ Scare(P) }
                set Graces = Now() + 2.0
                if (Solo[]):
                    set LivesLeft -= 1
                    if (LivesLeft <= 0):
                        spawn{ EndAfterScare("solo_out_of_lives") }
                    else:
                        spawn{ SoloRestart(P, S, G) }
                else:
                    spawn{ WaitForRevive(P, Here) }
                    Free := for (Q : Players(), not Runner(Q).Held?) do Q
                    if (Free.Length = 0):
                        spawn{ EndAfterScare("all_caught") }
                set Prey = false
                SetMood(beast_mood.Search, NearSpot(S, G.Pos, 900.0))
                CalmMusic()

    Scare(P:player)<suspends>:void =
        Freeze(P, true)
        SfxFor("jumpscare", P)
        GetHud(P).JumpScare()

    EndAfterScare(Why:string)<suspends>:void =
        Sleep(1.4)
        EndRun(Why)

    EndRun(Why:string):void =
        set GameOver = true
        Print("BT|GAMEOVER reason={Why}")

    # Solo with a life left: back to the train door, the beast back to his end of the map.
    SoloRestart(P:player, S:stop_data, G:walker_giant)<suspends>:void =
        Sleep(1.4)
        Freeze(P, false)
        if (InStop?):
            Place(P, AtStop(S, LandForward, 0.0, 120.0), 0.0)
            set G.Pos = AtStop(S, BeastStart, 0.0, 0.0)
            SetMood(beast_mood.Wander, AtStop(S, BeastStart - 500.0, GetRandomFloat(-900.0, 900.0), 0.0))
            set Graces = Now() + 4.0
            set Runner(P).Held = false
            GetHud(P).ShowToast("CAUGHT!  {LivesLeft} life left")

    # Held where he got you. A friend who reaches you within ReviveSeconds frees you, otherwise you wait for the next stop.
    WaitForRevive(P:player, Where:vector3)<suspends>:void =
        T0 := Now()
        R := Runner(P)
        Sleep(1.4)
        spawn{ GetHud(P).ShowToast("CAUGHT!  A friend has 30 seconds to free you") }
        loop:
            Sleep(0.25)
            if (not InStop? or GameOver? or not R.Held?):
                break
            if (Now() - T0 > ReviveSeconds):
                Print("BT|REVIVE none")
                spawn{ GetHud(P).ShowToast("Nobody came. You are back at the next stop") }
                break
            Savers := for (Q : Players(), Q <> P, not Runner(Q).Held?, Runner(Q).HideAt < 0, There := Spot[Q], Flat(There, Where) < ReviveCm) do Q
            if (Friend := Savers[0]):
                Freeze(P, false)
                set R.Held = false
                set R.DeafUntil = Now() + 1.0
                Print("BT|REVIVED after_s={Now() - T0}")
                Unlock(Friend, "revive")
                spawn{ GetHud(P).ShowToast("You are free. RUN!") }
                break

    # ------------------------------------------------------------------ seeds and bottles
    DropPickup(Sim:entity, Where:vector3, IsSeed:logic):void =
        E := entity{}
        Sim.AddEntities(array{E})
        T := transform_component{Entity := E}
        Use := basic_interactable_component{Entity := E, CanInteractMessage := BTMsg(if (IsSeed?) then "Pick up seed" else "Pick up bottle")}
        if (IsSeed?):
            E.AddComponents(array{T, Train.SM_Seed{Entity := E}, Use})
        else:
            E.AddComponents(array{T, Train.SM_Bottle{Entity := E}, Use})
        E.SetGlobalTransform(transform{Translation := Where + V(0.0, 0.0, if (IsSeed?) then 35.0 else 3.0), Rotation := MakeRotationFromYawPitchRollDegrees(GetRandomFloat(0.0, 360.0), 0.0, 0.0), Scale := V(1.0, 1.0, 1.0)})
        K := bt_pickup{Root := E, Spot := Where, IsSeed := IsSeed}
        set Pickups += array{K}
        Use.SucceededEvent.Subscribe(bt_pickup_use{Dev := Self, K := K}.OnUse)

    # Press E at a seed or bottle to take it.
    TakePickup(K:bt_pickup, A:agent):void =
        if (P := player[A], InStop?, R := Runner(P), not R.Held?, R.HideAt < 0, (for (O : Pickups, O = K) do O).Length > 0):
            if (K.IsSeed? or R.Bottles < 3):
                set Pickups = for (Other : Pickups, Other <> K) do Other
                K.Root.RemoveFromParent()
                SfxFor("pick", P)
                if (K.IsSeed?):
                    set R.Carry += 1
                else:
                    set R.Bottles += 1
                    spawn{ GetHud(P).ShowToast("BOTTLE!  Press fire to throw it. He runs to the noise.") }
            else:
                spawn{ GetHud(P).ShowToast("You can only carry 3 bottles") }

    # Walk up to the hopper by the train door to put your seeds in.
    PickUp(S:stop_data, Need:int):void =
        Hopper := AtStop(S, HopperForward, HopperLeft, 0.0)
        for (P : Players(), not Runner(P).Held?, Runner(P).HideAt < 0, Here := Spot[P]):
            R := Runner(P)
            if (R.Carry > 0, Flat(Here, Hopper) < 330.0):
                WasFull := if (SeedsIn >= Need) then true else false
                Over := Max(SeedsIn + R.Carry - Max(SeedsIn, Need), 0)
                set SeedsIn += R.Carry
                set R.Seeds += R.Carry
                Print("BT|HOPPER +{R.Carry} now={SeedsIn}/{Need}")
                set R.Carry = 0
                Sfx("seedin", Hopper)
                if (R.Seeds >= 10):
                    Unlock(P, "seeds10")
                Line := if (Over > 0) then GreedBonus(P, Over) else if (SeedsIn >= Need, not WasFull?) then "THE TRAIN IS READY!\nGet inside, or grab extra seeds for a bonus...\nbut every extra seed makes him faster" else if (SeedsIn >= Need) then "THE TRAIN IS READY!" else "{Need - SeedsIn} more to go"
                for (H : Huds):
                    spawn{ H.ShowToast(Line) }

    # Every 2 extra seeds = one more bottle for the player who brought them (max 3), and he gets angrier.
    GreedBonus(P:player, Over:int):string =
        R := Runner(P)
        Before := Greed
        set Greed += Over
        Bonus := (if (X := Quotient[Greed, 2]) then X else 0) - (if (X := Quotient[Before, 2]) then X else 0)
        set R.Bottles = Min(R.Bottles + Bonus, 3)
        Print("BT|GREED extra={Greed} bottles+{Bonus}")
        SfxAll("whistle")
        Sfx("growl", BeastAt)
        Got := if (Bonus > 0) then "  +{Bonus} BOTTLE" else ""
        "BONUS SEEDS: {Greed}{Got}\nHe heard that. He is getting FASTER..."

    # Slow reveal: stop 1 you only hear him (he shows himself when he is on you), stop 2 a bit more, then always.
    Shown(G:walker_giant)<transacts><decides>:void =
        Near := for (P : Players(), Here := Spot[P], Flat(Here, G.Pos) < (if (CurLap <= 1) then 900.0 else 2200.0)) do P
        CurLap >= 3 or Near.Length > 0 or (CurLap = 2 and Mood = beast_mood.Chase)

    # Heartbeat for each free player: starts at 28 m, every 8 s; under 16 m every 4 s; under 8 m every 2 s.
    Heartbeat(G:walker_giant):void =
        for (P : Players(), not Runner(P).Held?, Here := Spot[P]):
            D := Flat(Here, G.Pos)
            Every := if (D < 800.0) then 2.0 else if (D < 1600.0) then 4.0 else if (D < 2800.0) then 8.0 else 0.0
            Beat := HeartAt[P] or -100.0
            if (Every > 0.0, Now() - Beat >= Every, set HeartAt[P] = Now()):
                SfxFor("heart", P)

    # ------------------------------------------------------------------ hiding
    HidePos(I:int)<transacts>:vector3 = if (H := Hides[I]) then V(H(0), H(1), 0.0) else BeastAt + V(100000.0, 0.0, 0.0)

    # Yaw that faces (DF, DL), with this engine's yaw direction (measured like the beast's).
    FaceYaw(DF:float, DL:float)<transacts>:float =
        Test := V(1.0, 0.0, 0.0) * MakeRotationFromYawPitchRollDegrees(90.0, 0.0, 0.0)
        (if (Test.Left > 0.0) then 1.0 else -1.0) * ArcTan(DL, DF) * 180.0 / PiFloat

    AddHideProp(Sim:entity, H:tuple(float, float, float, float, float)):void =
        E := entity{}
        Sim.AddEntities(array{E})
        T := transform_component{Entity := E}
        Use := basic_interactable_component{Entity := E, CanInteractMessage := BTMsg(if (H(4) > 0.5) then "Hide under the table" else "Hide in the locker")}
        if (H(4) > 0.5):
            E.AddComponents(array{T, Train.SM_Table{Entity := E}, Use})
        else:
            E.AddComponents(array{T, Train.SM_Locker{Entity := E}, Use})
        E.SetGlobalTransform(transform{Translation := V(H(0), H(1), 0.0), Rotation := MakeRotationFromYawPitchRollDegrees(FaceYaw(H(2), H(3)), 0.0, 0.0), Scale := V(1.0, 1.0, 1.0)})
        Use.SucceededEvent.Subscribe(bt_hide_use{Dev := Self, I := HideProps.Length}.OnUse)
        set HideProps += array{E}

    Taken(I:int)<transacts><decides>:void =
        (for (P : Players(), Runner(P).HideAt = I) do P).Length > 0

    # E while hiding = get out (the E mapping is only on while you hide).
    OnInteract(Arg:tuple(player, logic)):void =
        P := Arg(0)
        R := Runner(P)
        if (R.HideAt >= 0, Now() - R.HidSince > 0.5):
            LeaveHide(P, R)

    UseHide(I:int, A:agent):void =
        if (P := player[A], InStop?, R := Runner(P), not R.Held?, R.HideAt < 0):
            if (Taken[I]):
                spawn{ GetHud(P).ShowToast("Someone is already hiding there") }
            else:
                EnterHide(P, R, I)

    EnterHide(P:player, R:bt_runner, I:int):void =
        if (H := Hides[I], C := P.GetFortCharacter[]):
            set R.HideAt = I
            set R.QuietFrom = -1.0
            set R.QuietNext = Now() + GetRandomFloat(1.5, 3.0)
            set R.DeafUntil = Now() + 1.0
            set R.LastAt = false
            set R.Speed = 0.0
            set R.HidSince = Now()
            # You look out from inside: through the top vent of the locker, or under the lifted front of the tablecloth.
            Eye := if (H(4) > 0.5) then V(H(0), H(1), 16.0) else V(H(0) - H(3) * 24.0 + H(2) * 24.0, H(1) + H(2) * 24.0 + H(3) * 24.0, 175.0)
            var Cam:logic = false
            if (K := (for (J -> Q : HideCams, not CamUsed[J]) do J)[0], Free := HideCams[K], set CamOf[P] = K):
                MoveCamera(Free, Eye.Forward, Eye.Left, Eye.Up, H(2), H(3))
                FPOff(P)
                Free.AddTo(P)
                set Cam = true
            Parked := if (C.TeleportTo[V(H(0), H(1), ParkUp), MakeRotationFromYawPitchRollDegrees(FaceYaw(H(2), H(3)), 0.0, 0.0)]) then true else false
            C.Hide()
            C.PutInStasis(stasis_args{AllowTurning := false, AllowFalling := false, AllowEmotes := false})
            if (Keys := GetPlayerInput[P]):
                Keys.AddInputMapping(Character.InteractMapping)
            Print("BT|HIDE in={I} kind={H(4)} camera={OnOff(Cam)} parked={OnOff(Parked)}")
            # He saw you get in: hiding does not work, he comes straight for it.
            if (Mood = beast_mood.Chase, Who := Prey?, Who = P):
                Print("BT|HIDE seen")
                if (set NoisyAt[I] = Now()) {}
                set Prey = false
                SetMood(beast_mood.Investigate, V(H(0), H(1), 0.0))
            spawn{ GetHud(P).ShowToast("HIDING\nWhen he is close, click inside the GREEN to stay quiet.\nPress E to get out.") }

    CamUsed(J:int)<transacts><decides>:void =
        (for (P -> C : CamOf, C = J) do P).Length > 0

    LeaveHide(P:player, R:bt_runner):void =
        if (K := CamOf[P], K >= 0, Cam := HideCams[K]):
            Cam.RemoveFrom(P)
        FPOn(P)
        if (set CamOf[P] = -1) {}
        if (Keys := GetPlayerInput[P]):
            Keys.RemoveInputMapping(Character.InteractMapping)
        if (H := Hides[R.HideAt], C := P.GetFortCharacter[]):
            C.Show()
            C.ReleaseFromStasis()
            Place(P, V(H(0) + H(2) * 120.0, H(1) + H(3) * 120.0, 120.0), FaceYaw(H(2), H(3)))
            Print("BT|HIDE out={R.HideAt}")
        set R.CampSince = Now()
        set R.HideAt = -1
        set R.QuietFrom = -1.0
        GetHud(P).SetQuiet(false, 0.0, false)

    # Ten times a second for everyone hiding: the keep-quiet bar while he is close, and is he opening your hiding place?
    Quiet(Sim:entity, S:stop_data, G:walker_giant, Frenzy:logic):void =
        for (P : Players(), R := Runner(P), R.HideAt >= 0):
            At := HidePos(R.HideAt)
            Close := if (Flat(At, G.Pos) < QuietCm) then true else false
            if (R.QuietFrom >= 0.0):
                T := (Now() - R.QuietFrom) / QuietWindow
                if (T >= 1.0):
                    MadeNoise(P, R, "missed")
                else:
                    GetHud(P).SetQuiet(true, T, if (T >= 1.0 - BTQuietGreen) then true else false)
            else if (Close?, Now() >= R.QuietNext):
                set R.QuietFrom = Now()
                GetHud(P).SetQuiet(true, 0.0, false)
            if (Frenzy?, set NoisyAt[R.HideAt] = Now()) {}
            if (NoiseAt := NoisyAt[R.HideAt], Now() - NoiseAt < NoisyFor, Flat(At, G.Pos) < CatchCm + 80.0, Now() >= Graces):
                Print("BT|HIDE found")
                LeaveHide(P, R)
                CatchPlayer(Sim, S, G, P)

    QuietClick(P:player, R:bt_runner):void =
        if (R.QuietFrom >= 0.0):
            T := (Now() - R.QuietFrom) / QuietWindow
            if (T >= 1.0 - BTQuietGreen):
                set R.QuietFrom = -1.0
                set R.QuietNext = Now() + GetRandomFloat(2.5, 4.5)
                GetHud(P).SetQuiet(false, 0.0, false)
                Print("BT|QUIET ok")
            else:
                MadeNoise(P, R, "early")

    # A rattle from your hiding place: he goes to look, and if he gets there in time he finds you.
    MadeNoise(P:player, R:bt_runner, Why:string):void =
        set R.QuietFrom = -1.0
        set R.QuietNext = Now() + GetRandomFloat(2.5, 4.5)
        GetHud(P).SetQuiet(false, 0.0, false)
        At := HidePos(R.HideAt)
        if (set NoisyAt[R.HideAt] = Now()) {}
        Sfx("step", At)
        Print("BT|QUIET fail={Why}")
        spawn{ GetHud(P).ShowToast("You made a noise!") }
        if (InStop?, Flat(At, BeastAt) < HearCm):
            set Prey = false
            if (Mood <> beast_mood.Investigate):
                Sfx("growl", BeastAt)
            SetMood(beast_mood.Investigate, At)

    # Searching: one time in three he checks a nearby hiding place, otherwise a spot around him.
    Prowl(S:stop_data, From:vector3):vector3 =
        var Pick:vector3 = NearSpot(S, From, 700.0)
        if (GetRandomInt(0, 2) = 0):
            var Best:float = 1600.0
            for (I -> H : Hides, D := Flat(From, V(H(0), H(1), 0.0)), D < Best, D > 300.0):
                set Best = D
                set Pick = V(H(0) + H(2) * 160.0, H(1) + H(3) * 160.0, 0.0)
        Pick

    OnThrow(Arg:tuple(player, logic)):void =
        P := Arg(0)
        R := Runner(P)
        if (R.HideAt >= 0):
            QuietClick(P, R)
        else if (InStop?, not R.Held?, R.Bottles > 0, C := P.GetFortCharacter[], Sim := GetSimulationEntity[], Here := Spot[P]):
            set R.Bottles -= 1
            Print("BT|THROW left={R.Bottles}")
            Look := ViewDirection(C)
            Aim := V(Look(0), Look(1), Look(2))
            spawn{ FlyBottle(Sim, Here + V(0.0, 0.0, 70.0), Aim) }

    # A simple arc: 15 m/s and gravity. It shatters on the ground or on cover, and he runs to the sound.
    FlyBottle(Sim:entity, From:vector3, Dir:vector3)<suspends>:void =
        E := entity{}
        Sim.AddEntities(array{E})
        E.AddComponents(array{transform_component{Entity := E}, Train.SM_Bottle{Entity := E}})
        var Here:vector3 = From + Dir * 60.0
        var Vel:vector3 = Dir * 1500.0 + V(0.0, 0.0, 260.0)
        var Prev:float = Now()
        var Spin:float = 0.0
        loop:
            E.SetGlobalTransform(transform{Translation := Here, Rotation := MakeRotationFromYawPitchRollDegrees(0.0, Spin, 0.0), Scale := V(1.0, 1.0, 1.0)})
            Sleep(0.0)
            Dt := Now() - Prev
            set Prev = Now()
            set Vel = Vel - V(0.0, 0.0, 980.0 * Dt)
            set Here = Here + Vel * Dt
            set Spin += 720.0 * Dt
            Walls := for (Box : Cover, Abs(Here.Forward - Box(0)) < Box(2), Abs(Here.Left - Box(1)) < Box(3), Here.Up < Box(4)) do 1
            if (Here.Up <= 8.0 or Walls.Length > 0):
                break
        E.RemoveFromParent()
        Sfx("glass", Here)
        Print("BT|SMASH at={Here.Forward},{Here.Left}")
        Lure(Here)

    # ------------------------------------------------------------------ screen
    Draw(S:stop_data, TimeLeft:float, Need:int, Frenzy:logic):void =
        Secs := if (X := Ceil[Max(TimeLeft, 0.0)]) then X else 0
        M := if (X := Quotient[Secs, 60]) then X else 0
        Sec := if (X := Mod[Secs, 60]) then X else 0
        Pad := if (Sec < 10) then "0" else ""
        Text := if (Frenzy?) then "NO SEEDS, NO TRAIN" else "{M}:{Pad}{Sec}"
        Hot := if (TimeLeft < 10.5) then true else false
        Alone := if (Solo[]) then true else false
        for (P -> H : Huds):
            R := Runner(P)
            H.SetClock(Text, Hot, "{ModeName(Mode)}  -  STOP {CurLap} OF {StopsToWin}  -  {S.Name}")
            Mine := if (R.Carry > 0) then "   (+{R.Carry})" else ""
            Hearts := if (Alone?) then LivesLeft else if (R.Held?) then 0 else 1
            H.SetCounts(Hearts, if (Alone?) then SoloLives else 1, "{SeedsIn} / {Need}{Mine}", R.Bottles)
            Loud := if (IsLoud[P, R]) then true else false
            H.SetNoise(if (Loud?) then 1.0 else R.Speed / 900.0, Loud)
            Hunted := if (Mood = beast_mood.Chase, Who := Prey?, Who = P) then true else false
            H.SetHint(if (R.HideAt >= 0) then "E: GET OUT" else "")
            if (R.Held?):
                H.SetEye(0, "")
            else if (R.HideAt >= 0):
                Close := if (Flat(BeastAt, HidePos(R.HideAt)) < QuietCm) then true else false
                if (Close?) then H.SetEye(1, "He is close... stay quiet") else H.SetEye(0, "")
            else if (Frenzy? or Hunted?):
                H.SetEye(2, "RUN!  HE SEES YOU!")
            else if (Heard[P]?):
                H.SetEye(1, "HE HEARS YOU!")
            else if (Mood = beast_mood.Lured):
                H.SetEye(1, "He went for the bottle. GO!")
            else if (Mood = beast_mood.Search):
                H.SetEye(1, "He is looking for you...")
            else if (Mood = beast_mood.Investigate):
                H.SetEye(1, "He heard something...")
            else:
                H.SetEye(0, "")

    Lobby()<suspends>:void =
        set Mode = 0
        set StartPressed = false
        var PanelOn:[player]logic = map{}
        loop:
            Sleep(0.1)
            var Picked:int = 0
            for (P : GetPlayspace().GetPlayers()):
                H := GetHud(P)
                if (C := P.GetFortCharacter[], Body := C.GetEntity[]):
                    At := Body.GetGlobalTransform().Translation
                    InStation := if (At.Forward < DoorForward, At.Forward > DoorForward - 2600.0) then true else false
                    if (Abs(At.Forward - DoorForward) < 130.0, Abs(At.Left) < 1536.0):
                        set Picked = if (At.Left > 512.0) then 1 else if (At.Left < -512.0) then 3 else 2
                    # Stats and achievements pop up only beside the side walls (trophies left, stats right).
                    Near := if (InStation?, Abs(At.Left) > WallLeft) then true else false
                    if (Near <> (PanelOn[P] or false), set PanelOn[P] = Near):
                        if (Near?) then ShowPanel(P, H) else H.HideLobby()
            if (Picked > 0, Picked <> Mode):
                set Mode = Picked
                Print("BT|DOOR picked={ModeName(Mode)}")
                for (H : Huds):
                    spawn{ H.ShowToast("{ModeName(Mode)} PICKED\nRead the rules, then press START GAME") }
            if (StartPressed?):
                set StartPressed = false
                if (Mode > 0):
                    break
                for (H : Huds):
                    spawn{ H.ShowToast("Walk through a door first!\nEASY, MEDIUM or HARD") }
        Print("BT|BOARD mode={ModeName(Mode)} players={GetPlayspace().GetPlayers().Length}")
        for (I := 0..BoardSeconds - 1):
            for (H : Huds):
                H.SetCountdown("{ModeName(Mode)}:  LEAVING IN {BoardSeconds - I}")
            Sleep(1.0)
        ApplyMode()
        for (H : Huds):
            H.HideLobby()
            H.SetCountdown("")

    ListenStart():void =
        for (O : GetCreativeObjectsWithTag(start_button_tag{}), B := button_device[O]):
            B.SetInteractionText(BTMsg("START GAME"))
            B.InteractedWithEvent.Subscribe(OnStart)
            Print("BT|START button found")

    OnStart(Who:agent):void =
        set StartPressed = true

    ApplyMode():void =
        if (Mode = 3):
            set StopsToWin = 12
            set StopSeconds = 60.0
            # zaiyh: Hard = the beast moves very fast. 650 beats a run (547); a mega sprint (775) beats him.
            set WalkCm = 300.0
            set ChaseCm = 650.0
            set GiveUpSeconds = 6.0
            set SoloLives = 1
            set SeedsNeeded = 5
            set StartBottles = 0
            set QuietWindow = 0.9
        else if (Mode = 2):
            set StopsToWin = 6
            set StopSeconds = 75.0
            set WalkCm = 210.0
            set ChaseCm = 500.0
            set GiveUpSeconds = 4.5
            set SoloLives = 2
            set SeedsNeeded = 4
            set StartBottles = 1
            set QuietWindow = 1.2
        else:
            set StopsToWin = 3
            set StopSeconds = 90.0
            set WalkCm = 160.0
            set ChaseCm = 420.0
            set GiveUpSeconds = 3.0
            set SoloLives = 2
            set SeedsNeeded = 3
            set StartBottles = 2
            set QuietWindow = 1.5
        Print("BT|MODE picked={Mode} stops={StopsToWin} walk={WalkCm} chase={ChaseCm} lives={SoloLives} seconds={StopSeconds} seeds={SeedsNeeded} bottles={StartBottles}")

    ModeName(M:int)<computes>:string = if (M = 3) then "HARD" else if (M = 2) then "MEDIUM" else "EASY"

    GetHud(P:player):bt_hud =
        if (H := Huds[P]) then H else:
            H := bt_hud{}
            H.Attach(P)
            if (set Huds[P] = H) {}
            H

    ShowPanel(P:player, H:bt_hud):void =
        Pr := GetProfile(P)
        Bank := BTSeeds[P] or 0
        var Lines:string = ""
        for (A : BTAchievements):
            Mark := if (HasAch[Pr, A.Id]) then "[X] " else "[   ] "
            set Lines += Mark + A.Name + " - " + A.How + "\n"
        H.ShowLobby("BEAST TRAIN\n\nSeeds banked: {Bank}     Runs: {Pr.Runs}     Best: {Pr.BestStops} stops\nWins:  Easy {Pr.WinsEasy}   Medium {Pr.WinsMedium}   Hard {Pr.WinsHard}\n\nACHIEVEMENTS  {Pr.Unlocked.Length} / {BTAchievements.Length}\n" + Lines)

    Unlock(P:player, Id:string):void =
        Pr := GetProfile(P)
        if (not HasAch[Pr, Id]):
            if (set BTProfile[P] = bt_profile{Unlocked := Pr.Unlocked + array{Id}, WinsEasy := Pr.WinsEasy, WinsMedium := Pr.WinsMedium, WinsHard := Pr.WinsHard, BestStops := Pr.BestStops, TotalStops := Pr.TotalStops, Runs := Pr.Runs}):
                Print("BT|ACH {Id}")
                for (A : BTAchievements, A.Id = Id, H := Huds[P]):
                    spawn{ H.ShowToast("ACHIEVEMENT UNLOCKED\n{A.Name} - {A.How}") }

    Results()<suspends>:void =
        Won := if (GameOver?) then false else true
        for (I -> P : Players()):
            R := Runner(P)
            Pr := GetProfile(P)
            Bank := (BTSeeds[P] or 0) + R.Seeds
            if (set BTSeeds[P] = Bank) {}
            WE := Pr.WinsEasy + (if (Won?, Mode = 1) then 1 else 0)
            WM := Pr.WinsMedium + (if (Won?, Mode = 2) then 1 else 0)
            WH := Pr.WinsHard + (if (Won?, Mode = 3) then 1 else 0)
            Total := Pr.TotalStops + R.Stops
            if (set BTProfile[P] = bt_profile{Unlocked := Pr.Unlocked, WinsEasy := WE, WinsMedium := WM, WinsHard := WH, BestStops := Max(Pr.BestStops, R.Stops), TotalStops := Total, Runs := Pr.Runs + 1}) {}
            Print("BT|RESULT won={OnOff(Won)} mode={Mode} stops={R.Stops} seeds={R.Seeds} bank={Bank} runs={Pr.Runs + 1}")
            if (Won?):
                Unlock(P, if (Mode = 3) then "hard_win" else if (Mode = 2) then "medium_win" else "easy_win")
                if (R.CaughtInRun?) then Unlock(P, "close_call") else Unlock(P, "untouched")
                if (WE > 0, WM > 0, WH > 0):
                    Unlock(P, "all_modes")
            if (Bank >= 50):
                Unlock(P, "bank50")
            if (Total >= 25):
                Unlock(P, "stops25")
            New := GetProfile(P).Unlocked.Length - R.AchAtStart
            Freeze(P, false)
            GetHud(P).ShowResult(Won, "{ModeName(Mode)}  -  survived {R.Stops} of {StopsToWin} stops\n\nSeeds this run: {R.Seeds}     Seeds banked: {Bank}\nNew achievements: {New}\n\nBack to the station in a moment...")
            Place(P, LobbySpot + V(I * 150.0, 0.0, 0.0), 0.0)
        Sleep(8.0)
        for (H : Huds):
            H.HideResult()

    # ------------------------------------------------------------------ sound
    # Every sound is an Audio Player device (label SND_*), found by its tag. 3D ones are moved to where the noise is.
    var Sounds:[string]audio_player_device = map{}
    var Playing:[string]logic = map{}

    SetUpSound():void =
        FindSound("scream", snd_scream_tag{})
        FindSound("growl1", snd_growl1_tag{})
        FindSound("growl2", snd_growl2_tag{})
        FindSound("breath", snd_breath_tag{})
        FindSound("step", snd_step_tag{})
        FindSound("glass", snd_glass_tag{})
        FindSound("seedin", snd_seedin_tag{})
        FindSound("jumpscare", snd_jumpscare_tag{})
        FindSound("pick", snd_pick_tag{})
        FindSound("whistle", snd_whistle_tag{})
        FindSound("spotted", snd_spotted_tag{})
        FindSound("heart", snd_heart_tag{})
        FindSound("train", snd_train_tag{})
        FindSound("suspense", snd_suspense_tag{})
        FindSound("chase", snd_chase_tag{})
        Print("BT|SOUND found={Sounds.Length} of 15")

    FindSound(Key:string, Marker:tag):void =
        for (O : GetCreativeObjectsWithTag(Marker), D := audio_player_device[O]):
            if (set Sounds[Key] = D) {}

    # At a place in the world.
    Sfx(Key:string, Where:vector3):void =
        Name := if (Key = "growl") then (if (GetRandomInt(0, 1) = 0) then "growl1" else "growl2") else Key
        if (D := Sounds[Name]):
            MoveDevice(D, Where.Forward, Where.Left, Where.Up + 150.0)
            D.Play()

    # Only for one player, at full volume.
    SfxFor(Key:string, P:player):void =
        if (D := Sounds[Key]):
            D.Play(P)

    SfxAll(Key:string):void =
        if (D := Sounds[Key]):
            for (P : Players()):
                D.Play(P)

    # Loops: starting one that already plays does nothing.
    Music(Key:string, On:logic):void =
        Was := Playing[Key] or false
        if (On <> Was, D := Sounds[Key]):
            if (set Playing[Key] = On) {}
            for (P : Players()):
                if (On?) then D.Play(P) else D.Stop(P)
            if (Key = "chase", On?, InStop?):
                SfxAll("spotted")

