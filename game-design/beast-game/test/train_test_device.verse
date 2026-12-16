# Grey-block proof test for the beast train. Throwaway code.
# Tests: 1) still train with scenery looping past, 2) beast chases and catches,
# 3) beast at 1x, 2x and 4x size, 4) teleporting, 5) saved seeds.
using { /Fortnite.com/Devices }
using { /Fortnite.com/AI }
using { /Fortnite.com/Characters }
using { /Fortnite.com/Playspaces }
using { /Verse.org/Simulation }
using { /Verse.org/SceneGraph }
using { /Verse.org/SceneGraph/KeyframedMovement }
using { /Verse.org/SpatialMath }
using { /UnrealEngine.com/BasicShapes }

# Saved per player between sessions (test 5)
var BTSeeds<internal>:weak_map(player, int) = map{}

train_test_device := class(creative_device):

    TrainForward:float = 0.0
    TrainLeft:float = 4000.0
    TrainUp:float = 400.0
    StopLeft:float = -6000.0
    PillarGap:float = 800.0
    RideSeconds:float = 20.0
    # Time limit per stop (zaiyh 2026-12-16), set per mode in ApplyMode and shown as a countdown.
    var StopSeconds:float = 90.0
    var ClockText:string = ""

    # One NPC Spawner per beast size, in the same order as BeastSizes. Each stop uses the next one.
    @editable BeastSpawners:[]npc_spawner_device = array{}
    # Labels for the log only: the real size is the Scale set on each spawner's character.
    @editable BeastSizes:[]float = array{1.0, 2.0, 4.0}
    # Catch distance at 1x, in cm, multiplied by the size.
    CatchRadius:float = 200.0
    # The beast appears this far down the stop from the players (they land at Forward -1500).
    BeastForward:float = 1500.0
    # Use the Blender giant instead of the NPC spawners (the NPC Scale Modifier is broken in play).
    @editable UseGiant:logic = true
    # Slow giant walk, cm/s (a player runs ~450). Kept easy for younger players.
    var GiantSpeed:float = 120.0
    # Caught when this close to the giant's centre (under its head), cm.
    GiantCatchCm:float = 350.0
    # Loud players (sprinting, or jumped in the last LoudSeconds) within HearCm make the giant hurry.
    # GiantFastSpeed stays under a sprinting player (~650 cm/s), so sprinting away still works: easy for kids.
    var GiantFastSpeed:float = 400.0
    HearCm:float = 4000.0
    LoudSeconds:float = 3.0
    # Caught rule (zaiyh): drop half your seeds (rounded in your favour), wait at the hold spot; a teammate who
    # reaches you within ReviveSeconds frees you, otherwise you ride the train on to the next stop.
    ReviveSeconds:float = 30.0
    ReviveCm:float = 300.0
    HoldLeft:float = 2500.0
    # zaiyh: a revived player can be caught again; everyone caught at once ends the game; solo has SoloLives per stop.
    var SoloLives:int = 2
    # Modes (zaiyh 2026-12-16): Easy 3 stops; Medium 6 stops, beast a little faster; Hard 12 stops, beast faster, 1 life.
    # Players pick by stepping on one of three pads at spawn (kids can't miss a pad; buttons need exact aim).
    # Nobody picks within ModePickSeconds -> Easy.
    @editable EasyPad:trigger_device = trigger_device{}
    @editable MediumPad:trigger_device = trigger_device{}
    @editable HardPad:trigger_device = trigger_device{}
    # zaiyh 2026-12-16: pick a mode on its pad (you can change your mind), then step on START. Labels float over each pad.
    @editable StartPad:trigger_device = trigger_device{}
    @editable EasyLabel:billboard_device = billboard_device{}
    @editable MediumLabel:billboard_device = billboard_device{}
    @editable HardLabel:billboard_device = billboard_device{}
    @editable StartLabel:billboard_device = billboard_device{}
    var Mode:int = 1
    var StopsToWin:int = 3
    # Hearing (zaiyh): Easy hears only the tactical sprint (and jumps); Medium and Hard also hear normal running.
    # Judged by real speed: Fortnite's sprint flag stays "on" even while crouch-walking (played 21:00).
    # Measured 21:49: crouch-walk ~245 cm/s, regular run (W) 547, tactical sprint (Shift+W) 775. Crouch-walking is always quiet.
    var HearsRunning:logic = false
    RunCm:float = 330.0
    SprintCm:float = 660.0
    var Speeds:[player]float = map{}
    var LastAt:[player]vector3 = map{}
    # One run: seeds picked up this run (banked into BTSeeds at the end), who got caught, stops survived.
    var RunSeeds:[player]int = map{}
    var CaughtInRun:[player]logic = map{}
    var CaughtInStop:[player]logic = map{}
    var StopsSurvived:[player]int = map{}
    var AchAtStart:[player]int = map{}
    var HurriedThisStop:logic = false
    # A solo player who loses a life goes back to the stop's landing spot and the beast back to its start,
    # so the next catch is never a cheap one ~13 s later.
    var ResetBeast:logic = false
    var LivesLeft:int = 2
    var CurLap:int = 0
    var Huds:[player]bt_hud = map{}
    # Test aid: positions and speeds in the log. Turn off before publishing.
    DebugLogs:logic = true
    @editable EndGame:end_game_device = end_game_device{}
    # Horror sting for the caught player (Fortnite's MX_SurvivalHorror_DBNO_Victim_PickedUp cue on an Audio Player).
    @editable CaughtMusic:audio_player_device = audio_player_device{}
    var Held:[player]logic = map{}
    var GameOver:logic = false
    var Sprinting:[player]logic = map{}
    var JumpedAt:[player]float = map{}

    V(F:float, L:float, U:float)<computes>:vector3 = vector3{Forward := F, Left := L, Up := U}

    # Adds one cube. Size is in cm; the built-in cube is 100 cm.
    AddCube(Parent:entity, Pos:vector3, Size:vector3):entity =
        E := entity{}
        Parent.AddEntities(array{E})
        E.AddComponents(array{transform_component{Entity := E}, cube{Entity := E}})
        E.SetLocalTransform(transform{Translation := Pos, Rotation := IdentityRotation(), Scale := V(Size.Forward/100.0, Size.Left/100.0, Size.Up/100.0)})
        E

    OnBegin<override>()<suspends>:void =
        if (Sim := GetSimulationEntity[]):
            Print("BT|START")
            BuildTrain(Sim)
            BuildScenery(Sim)
            BuildStop(Sim)
            LoadSeeds()
            ListenLoud()
            spawn{ WatchPad(EasyPad, "Easy") }
            spawn{ WatchPad(MediumPad, "Medium") }
            spawn{ WatchPad(HardPad, "Hard") }
            spawn{ WatchPad(StartPad, "Start") }
            loop:
                Lobby()
                Lap := RunGame()
                Results(Lap)
        else:
            Print("BT|FAIL no simulation entity")

    RunGame()<suspends>:int =
        set GameOver = false
        for (P : GetPlayspace().GetPlayers()):
            if (set RunSeeds[P] = 0, set CaughtInRun[P] = false, set StopsSurvived[P] = 0, set AchAtStart[P] = GetProfile(P).Unlocked.Length) {}
        var Lap:int = 0
        loop:
            set Lap += 1
            set CurLap = Lap
            set Held = map{}
            set LivesLeft = SoloLives
            UpdateBars()
            MoveAll("TRAIN", Lap, V(TrainForward, TrainLeft, TrainUp + 120.0))
            WatchRide(Lap)
            MoveAll("STOP", Lap, V(-1500.0, StopLeft, 120.0))
            AddSeed()
            set HurriedThisStop = false
            set CaughtInStop = map{}
            RunBeast(Lap)
            if (GameOver?):
                Print("BT|RUNEND laps={Lap}")
                break
            StopDone()
            if (Lap >= StopsToWin):
                Print("BT|WIN stops={Lap}")
                break
        Lap

    BuildTrain(Sim:entity):void =
        AddCube(Sim, V(TrainForward, TrainLeft, TrainUp - 10.0), V(1600.0, 500.0, 20.0))
        AddCube(Sim, V(TrainForward, TrainLeft + 250.0, TrainUp + 50.0), V(1600.0, 20.0, 100.0))
        AddCube(Sim, V(TrainForward, TrainLeft - 250.0, TrainUp + 50.0), V(1600.0, 20.0, 100.0))
        AddCube(Sim, V(TrainForward + 800.0, TrainLeft, TrainUp + 50.0), V(20.0, 500.0, 100.0))
        AddCube(Sim, V(TrainForward - 800.0, TrainLeft, TrainUp + 50.0), V(20.0, 500.0, 100.0))

    # Evenly spaced pillars slide back by exactly one gap, then repeat, so the loop has no visible jump.
    BuildScenery(Sim:entity):void =
        Mover := entity{}
        Sim.AddEntities(array{Mover})
        Move := keyframed_movement_component{Entity := Mover}
        Mover.AddComponents(array{transform_component{Entity := Mover}, Move})
        Mover.SetLocalTransform(transform{Translation := V(TrainForward, TrainLeft, 0.0), Rotation := IdentityRotation(), Scale := V(1.0, 1.0, 1.0)})
        for (I := -8..8):
            AddCube(Mover, V(I * PillarGap, 900.0, 400.0), V(120.0, 120.0, 800.0))
            AddCube(Mover, V(I * PillarGap, -900.0, 400.0), V(120.0, 120.0, 800.0))
            AddCube(Mover, V(I * PillarGap, 0.0, 200.0), V(80.0, 700.0, 20.0))
        Step := keyframed_movement_delta{Transform := transform{Translation := V(-PillarGap, 0.0, 0.0), Rotation := IdentityRotation(), Scale := V(0.0, 0.0, 0.0)}, Duration := 0.4, Easing := linear_easing_function{}}
        Move.SetKeyframes(array{Step}, loop_keyframed_movement_playback_mode{})
        Move.Play()

    BuildStop(Sim:entity):void =
        AddCube(Sim, V(0.0, StopLeft + 900.0, 200.0), V(600.0, 100.0, 400.0))
        AddCube(Sim, V(700.0, StopLeft - 700.0, 200.0), V(100.0, 900.0, 400.0))
        AddCube(Sim, V(-600.0, StopLeft - 200.0, 200.0), V(300.0, 300.0, 400.0))

    MoveAll(Where:string, Lap:int, Pos:vector3):void =
        var Moved:int = 0
        Players := GetPlayspace().GetPlayers()
        for (Index -> P : Players, Char := P.GetFortCharacter[]):
            Spot := V(Pos.Forward + (Index * 150.0), Pos.Left, Pos.Up)
            if (Char.TeleportTo[Spot, IdentityRotation()]):
                set Moved += 1
        Print("BT|TELEPORT lap={Lap} to={Where} moved={Moved} of={Players.Length}")

    # Anyone who stands still should not drift or sink while the scenery moves.
    WatchRide(Lap:int)<suspends>:void =
        Sleep(3.0)
        var First:[player]vector3 = map{}
        var Worst:float = 0.0
        for (P : GetPlayspace().GetPlayers(), Body := P.GetFortCharacter[].GetEntity[]):
            if (set First[P] = Body.GetGlobalTransform().Translation) {}
        var Ticks:int = 0
        loop:
            if (Ticks >= 100):
                break
            Sleep((RideSeconds - 3.0) / 100.0)
            set Ticks += 1
            for (P : GetPlayspace().GetPlayers(), Body := P.GetFortCharacter[].GetEntity[], Start := First[P]):
                D := Distance(Start, Body.GetGlobalTransform().Translation)
                if (D > Worst):
                    set Worst = D
        Print("BT|RIDE lap={Lap} biggest_drift_cm={Worst}")

    # Sprint and jump are the "loud" actions for now (Fortnite has no general noise event for players).
    ListenLoud():void =
        for (P : GetPlayspace().GetPlayers(), Char := P.GetFortCharacter[]):
            Char.SprintedEvent().Subscribe(OnSprinted)
            Char.JumpedEvent().Subscribe(OnJumped)

    OnSprinted(Arg:tuple(fort_character, logic)):void =
        if (A := Arg(0).GetAgent[], P := player[A], set Sprinting[P] = Arg(1)):
            Print("BT|LOUD sprint={OnOff(Arg(1))} t={GetSimulationElapsedTime()}")

    OnJumped(Char:fort_character):void =
        if (A := Char.GetAgent[], P := player[A], set JumpedAt[P] = GetSimulationElapsedTime()):
            Print("BT|LOUD jump t={GetSimulationElapsedTime()}")

    # Loud = sprinting, a jump in the last LoudSeconds, or moving faster than this mode lets you (see HearsRunning).
    IsLoud(P:player)<transacts><decides>:void =
        Limit := if (HearsRunning?) then RunCm else SprintCm
        (GetSimulationElapsedTime() - (JumpedAt[P] or -100.0) < LoudSeconds) or ((Speeds[P] or 0.0) > Limit)

    OnOff(L:logic)<computes>:string = if (L?) then "on" else "off"

    LoadSeeds():void =
        for (P : GetPlayspace().GetPlayers()):
            if (Old := BTSeeds[P]):
                Print("BT|SEEDS loaded={Old}")
            else:
                Print("BT|SEEDS new player")
                if (set BTSeeds[P] = 0) {}

    # Lobby: the board shows the chosen mode, your saved stats and achievements. Pads change the mode, START begins.
    Lobby()<suspends>:void =
        for (P : GetPlayspace().GetPlayers()):
            GetHud(P)
        for (B : array{EasyPad, MediumPad, HardPad, StartPad}):
            B.Enable()
        ShowLabels()
        UpdateLobby()
        loop:
            Picked := race:
                block:
                    EasyPad.TriggeredEvent.Await()
                    1
                block:
                    MediumPad.TriggeredEvent.Await()
                    2
                block:
                    HardPad.TriggeredEvent.Await()
                    3
                block:
                    StartPad.TriggeredEvent.Await()
                    0
                block:
                    loop:
                        Sleep(1.0)
                        if (DebugLogs?):
                            for (P : GetPlayspace().GetPlayers(), C := P.GetFortCharacter[], Body := C.GetEntity[]):
                                At := Body.GetGlobalTransform().Translation
                                Print("BT|PICKPOS fwd={At.Forward} left={At.Left}")
                    -1
            if (Picked = 0):
                break
            set Mode = Picked
            Print("BT|MODE selected={ModeName(Mode)}")
            ShowLabels()
            UpdateLobby()
        ApplyMode()
        for (B : array{EasyPad, MediumPad, HardPad, StartPad}):
            B.Disable()
        StartLabel.SetText(BTMsg("{ModeName(Mode)} - GOOD LUCK"))
        for (H : Huds):
            H.HideLobby()

    ApplyMode():void =
        if (Mode = 3):
            set StopsToWin = 12
            set StopSeconds = 60.0
            set GiantSpeed = 170.0
            set GiantFastSpeed = 480.0
            set SoloLives = 1
            set HearsRunning = true
        else if (Mode = 2):
            set StopsToWin = 6
            set StopSeconds = 75.0
            set GiantSpeed = 150.0
            set GiantFastSpeed = 450.0
            set SoloLives = 2
            set HearsRunning = true
        else:
            set StopsToWin = 3
            set StopSeconds = 90.0
            set GiantSpeed = 120.0
            set GiantFastSpeed = 400.0
            set SoloLives = 2
            set HearsRunning = false
        Print("BT|MODE picked={Mode} stops={StopsToWin} speed={GiantSpeed} fast={GiantFastSpeed} solo_lives={SoloLives} stop_seconds={StopSeconds} hears_running={OnOff(HearsRunning)}")

    ModeName(M:int)<computes>:string = if (M = 3) then "HARD" else if (M = 2) then "MEDIUM" else "EASY"

    ModeRule(M:int)<computes>:string =
        if (M = 3) then "12 stops, 1:00 each. Fastest beast. Hears running, sprinting and jumping.\nCrouch-walk to sneak. Sprint only to escape. ONLY 1 LIFE."
        else if (M = 2) then "6 stops, 1:15 each. Faster beast. Hears running, sprinting and jumping.\nCrouch-walk to sneak. Sprint only to escape. 2 lives each stop."
        else "3 stops, 1:30 each. Slow beast. Only hears SPRINTING and jumping.\nRunning and crouch-walking are quiet. 2 lives each stop."

    ShowLabels():void =
        for (L : array{EasyLabel, MediumLabel, HardLabel, StartLabel}):
            L.SetTextSize(40)
        for (I -> L : array{EasyLabel, MediumLabel, HardLabel}, M := I + 1):
            Stops := if (M = 3) then 12 else if (M = 2) then 6 else 3
            L.SetText(BTMsg(if (M = Mode) then ">> {ModeName(M)} <<\n{Stops} stops - PICKED" else "{ModeName(M)}\n{Stops} stops"))
        StartLabel.SetText(BTMsg("START\nstep here to play {ModeName(Mode)}"))

    GetHud(P:player):bt_hud =
        if (H := Huds[P]) then H else:
            H := bt_hud{}
            H.Attach(P)
            if (set Huds[P] = H) {}
            H

    UpdateLobby():void =
        for (P -> H : Huds):
            Pr := GetProfile(P)
            Bank := BTSeeds[P] or 0
            var Lines:string = ""
            for (A : BTAchievements):
                Mark := if (HasAch[Pr, A.Id]) then "[X] " else "[   ] "
                set Lines += Mark + A.Name + " - " + A.How + "\n"
            H.ShowLobby("BEAST TRAIN\n\nMODE: {ModeName(Mode)}\n{ModeRule(Mode)}\n\n1. Stand on EASY, MEDIUM or HARD\n2. Step on START (behind you) to play\n\nSeeds banked: {Bank}     Runs: {Pr.Runs}     Best: {Pr.BestStops} stops\nWins:  Easy {Pr.WinsEasy}   Medium {Pr.WinsMedium}   Hard {Pr.WinsHard}\n\nACHIEVEMENTS  {Pr.Unlocked.Length} / {BTAchievements.Length}\n" + Lines)

    UpdateBars():void =
        Solo := if (GetPlayspace().GetPlayers().Length = 1) then true else false
        for (P -> H : Huds):
            Lives := if (Solo?) then "Lives {LivesLeft}" else "Free caught friends!"
            H.SetBar("{ModeName(Mode)}   |   Stop {CurLap} of {StopsToWin}{ClockText}   |   {Lives}   |   Seeds {RunSeeds[P] or 0}")

    Unlock(P:player, Id:string):void =
        Pr := GetProfile(P)
        if (not HasAch[Pr, Id]):
            if (set BTProfile[P] = bt_profile{Unlocked := Pr.Unlocked + array{Id}, WinsEasy := Pr.WinsEasy, WinsMedium := Pr.WinsMedium, WinsHard := Pr.WinsHard, BestStops := Pr.BestStops, TotalStops := Pr.TotalStops, Runs := Pr.Runs}):
                Print("BT|ACH {Id}")
                for (A : BTAchievements, A.Id = Id, H := Huds[P]):
                    spawn{ H.ShowToast("ACHIEVEMENT UNLOCKED\n{A.Name} - {A.How}") }

    # After a stop: everyone still free who was not caught this stop survived it.
    StopDone():void =
        for (P : GetPlayspace().GetPlayers(), not Held[P]?):
            if (Old := StopsSurvived[P], set StopsSurvived[P] = Old + 1) {}
            Unlock(P, "first_stop")
            if (not CaughtInStop[P]?, not HurriedThisStop?):
                Unlock(P, "quiet")

    Results(Lap:int)<suspends>:void =
        Won := if (GameOver?) then false else true
        for (P : GetPlayspace().GetPlayers()):
            Pr := GetProfile(P)
            Stops := StopsSurvived[P] or 0
            Got := RunSeeds[P] or 0
            Bank := (BTSeeds[P] or 0) + Got
            if (set BTSeeds[P] = Bank) {}
            WE := Pr.WinsEasy + (if (Won?, Mode = 1) then 1 else 0)
            WM := Pr.WinsMedium + (if (Won?, Mode = 2) then 1 else 0)
            WH := Pr.WinsHard + (if (Won?, Mode = 3) then 1 else 0)
            Total := Pr.TotalStops + Stops
            if (set BTProfile[P] = bt_profile{Unlocked := Pr.Unlocked, WinsEasy := WE, WinsMedium := WM, WinsHard := WH, BestStops := Max(Pr.BestStops, Stops), TotalStops := Total, Runs := Pr.Runs + 1}) {}
            Print("BT|RESULT won={OnOff(Won)} mode={Mode} stops={Stops} seeds={Got} bank={Bank} runs={Pr.Runs + 1}")
            if (Won?):
                Unlock(P, if (Mode = 3) then "hard_win" else if (Mode = 2) then "medium_win" else "easy_win")
                if (CaughtInRun[P]?) then Unlock(P, "close_call") else Unlock(P, "untouched")
                if (WE > 0, WM > 0, WH > 0):
                    Unlock(P, "all_modes")
            if (Bank >= 50):
                Unlock(P, "bank50")
            if (Total >= 25):
                Unlock(P, "stops25")
            New := GetProfile(P).Unlocked.Length - (AchAtStart[P] or 0)
            if (H := Huds[P]):
                H.ShowResult(Won, "{ModeName(Mode)}  -  survived {Stops} of {StopsToWin} stops\n\nSeeds this run: {Got}     Seeds banked: {Bank}\nNew achievements: {New}\n\nBack to the lobby in a moment...")
        MoveAll("LOBBY", Lap, V(-75.0, 0.0, 120.0))
        Sleep(8.0)
        for (H : Huds):
            H.HideResult()

    WatchPad(Pad:trigger_device, Name:string)<suspends>:void =
        loop:
            Who := Pad.TriggeredEvent.Await()
            if (A := Who?, C := A.GetFortCharacter[], Body := C.GetEntity[]):
                At := Body.GetGlobalTransform().Translation
                Print("BT|PAD {Name} at fwd={At.Forward} left={At.Left}")
            else:
                Print("BT|PAD {Name} (no agent)")

    EndRun(P:player, Why:string):void =
        set GameOver = true
        Print("BT|GAMEOVER reason={Why}")

    DropHalfSeeds(P:player):void =
        if (Old := RunSeeds[P], Dropped := Quotient[Old, 2], set RunSeeds[P] = Old - Dropped):
            Print("BT|DROP seeds_before={Old} dropped={Dropped} now={Old - Dropped}")

    # Frees P if a teammate who is not being held walks up within ReviveSeconds.
    WaitForRevive(P:player, Hold:vector3)<suspends>:void =
        T0 := GetSimulationElapsedTime()
        Print("BT|HELD wait_s={ReviveSeconds}")
        loop:
            Sleep(0.25)
            if (GameOver?):
                break
            if (GetSimulationElapsedTime() - T0 > ReviveSeconds):
                Print("BT|REVIVE none: rides the train to the next stop")
                break
            if (Mine := P.GetFortCharacter[], Me := Mine.GetEntity[], Flat(Me.GetGlobalTransform().Translation, Hold) > 600.0):
                Print("BT|REVIVE moved_off_hold (next lap started)")
                break
            var Saver:?vector3 = false
            var SaverP:?player = false
            for (Q : GetPlayspace().GetPlayers(), Q <> P, QC := Q.GetFortCharacter[], QB := QC.GetEntity[]):
                QPos := QB.GetGlobalTransform().Translation
                if (Flat(QPos, Hold) < ReviveCm):
                    set Saver = option{QPos}
                    set SaverP = option{Q}
            if (At := Saver?):
                if (Char := P.GetFortCharacter[], Char.TeleportTo[At + V(0.0, 150.0, 50.0), IdentityRotation()], set Held[P] = false):
                    Print("BT|REVIVED after_s={GetSimulationElapsedTime() - T0} (can be caught again)")
                if (Q := SaverP?):
                    Unlock(Q, "revive")
                break

    AddSeed():void =
        for (P : GetPlayspace().GetPlayers()):
            if (Old := RunSeeds[P], set RunSeeds[P] = Old + 1):
                Print("BT|SEEDS now={Old + 1}")
                if (Old + 1 >= 10):
                    Unlock(P, "seeds10")
        UpdateBars()

    # Tests 2 and 3: one beast per stop. It is removed when the stop ends.
    RunBeast(Lap:int)<suspends>:void =
        if (UseGiant?):
            RunGiant(Lap)
        else:
            RunNpcBeast(Lap)

    # The Blender giant (walker_giant.verse): walks to the nearest player, catches within GiantCatchCm.
    # Counts the stop down in the top bar and warns everyone when the train is about to leave.
    StopClock(Start:float)<suspends>:void =
        var Warned:logic = false
        loop:
            Left := Max(StopSeconds - (GetSimulationElapsedTime() - Start), 0.0)
            if (S := Ceil[Left], M := Quotient[S, 60], Sec := Mod[S, 60]):
                Pad := if (Sec < 10) then "0" else ""
                set ClockText = "   |   Train leaves in {M}:{Pad}{Sec}"
                if (S <= 10, not Warned?):
                    set Warned = true
                    Print("BT|CLOCK ten_seconds_left")
                    for (H : Huds):
                        spawn{ H.ShowToast("TRAIN LEAVES IN 10 SECONDS!") }
            UpdateBars()
            Sleep(1.0)

    RunGiant(Lap:int)<suspends>:void =
        Start := GetSimulationElapsedTime()
        if (Sim := GetSimulationEntity[]):
            G := MakeWalkerGiant(Sim, V(-3000.0, StopLeft, 0.0))
            set LastAt = map{}
            set Speeds = map{}
            set ResetBeast = false
            Print("BT|GIANT lap={Lap} spawned=yes yaw_sign={G.YawSign} pitch_sign={G.PitchSign}")
            race:
                WatchBeast(Lap, GiantCatchCm / CatchRadius, G.Root, StopSeconds - 1.0)
                WalkGiant(G)
                StopClock(Start)
            set ClockText = ""
            G.Remove()
            for (H : Huds):
                H.SetWarning(false)
        Remaining := StopSeconds - (GetSimulationElapsedTime() - Start)
        if (Remaining > 0.0, not GameOver?):
            Sleep(Remaining)

    WalkGiant(G:walker_giant)<suspends>:void =
        var PrevT:float = GetSimulationElapsedTime()
        T0 := PrevT
        var LastLog:float = PrevT
        var WasHurry:logic = false
        var Moved:float = 0.0
        # Right after a teleport the game reports a speed spike for a frame or two (played 21:14): not noise.
        var DeafUntil:float = T0 + 1.0
        loop:
            Sleep(0.0)
            Now := GetSimulationElapsedTime()
            Dt := Now - PrevT
            set PrevT = Now
            if (ResetBeast?):
                set ResetBeast = false
                set G.Pos = V(-3000.0, StopLeft, 0.0)
                set LastAt = map{}
                set Speeds = map{}
                set DeafUntil = Now + 1.0
                Print("BT|GIANT reset to start (player lost a life)")
            # Chase the nearest player within 60 m; a loud player within HearCm wins and makes it hurry.
            var Target:vector3 = G.Pos
            var Best:float = 100000.0   # chase from any distance: at 6000 the beast froze when players ran 60 m off (played 22:26)
            var Hurry:logic = false
            for (P : GetPlayspace().GetPlayers(), Char := P.GetFortCharacter[], PB := Char.GetEntity[]):
                At := PB.GetGlobalTransform().Translation
                D := Flat(At, G.Pos)
                # Horizontal speed, smoothed; a jump of over 3 m in one frame is a teleport, not movement.
                if (Prev := LastAt[P], Stepped := Flat(At, Prev), Stepped < 300.0, Dt > 0.0):
                    if (set Speeds[P] = (Speeds[P] or 0.0) * 0.85 + (Stepped / Dt) * 0.15) {}
                if (set LastAt[P] = At) {}
                Loud := if (Now >= DeafUntil, IsLoud[P]) then true else false
                if (H := Huds[P]):
                    H.SetWarning(if (Loud?, D < HearCm) then true else false)
                if (Loud? and D < HearCm and not Hurry?):
                    set Hurry = true
                    set Best = D
                    set Target = At
                else if (not Hurry? and D < Best):
                    set Best = D
                    set Target = At
            if (Hurry?):
                set HurriedThisStop = true
            if (Hurry <> WasHurry):
                Print("BT|GIANT hurry={OnOff(Hurry)} t={Now - T0} dist_cm={Best}")
                set WasHurry = Hurry
            set Moved += G.Step(Target, if (Hurry?) then GiantFastSpeed else GiantSpeed, Dt)
            if (Now - LastLog >= 1.0):
                set LastLog = Now
                Print("BT|CHASE t={Now - T0} dist_cm={Best} hurry={OnOff(Hurry)} walked_cm={Moved}")
                if (DebugLogs?):
                    for (P : GetPlayspace().GetPlayers()):
                        Print("BT|SPEED cm_s={Speeds[P] or 0.0} loud={OnOff(logic{IsLoud[P]})}")

    RunNpcBeast(Lap:int)<suspends>:void =
        Start := GetSimulationElapsedTime()
        if (I := Mod[Lap - 1, BeastSpawners.Length], Spawner := BeastSpawners[I]):
            Size := BeastSizes[I] or 0.0
            # SpawnAt gave nothing with the spawner off (played 16:31), so switch it on first. Take the
            # beast from SpawnAt or, if switching on spawned one at the device, from SpawnedEvent;
            # either way it is moved to the stop below.
            Spawner.Reset()
            MaybeBeast:?agent = race:
                block:
                    Spawned := Spawner.SpawnedEvent.Await()
                    option{Spawned}
                block:
                    Spawner.Enable()
                    Got := Spawner.SpawnAt(V(BeastForward, StopLeft, 50.0))
                    if (Got?):
                        Got
                    else:
                        Sleep(10.0)
                        false
            if (NpcAgent := MaybeBeast?, Char := NpcAgent.GetFortCharacter[], Body := Char.GetEntity[]):
                # Teleporting an NPC can break its pathing (Epic bug FORT-914617), so only move it when
                # it spawned at the device instead of the stop.
                Moved := if (Flat(Body.GetGlobalTransform().Translation, V(BeastForward, StopLeft, 0.0)) < 300.0) then "spawned_there" else if (Char.TeleportTo[V(BeastForward, StopLeft, 100.0), IdentityRotation()]) then "teleported" else "NO"
                Print("BT|BEAST lap={Lap} size={Size} spawned=yes moved_to_stop={Moved} spawn_s={GetSimulationElapsedTime() - Start}")
                WatchBeast(Lap, Size, Body, StopSeconds - (GetSimulationElapsedTime() - Start))
            else:
                Print("BT|BEAST lap={Lap} size={Size} spawned=NO within 10 s of Enable")
            Spawner.DespawnAll(false)
            Spawner.Disable()
        else:
            Print("BT|BEAST FAIL no spawners set on the device")
        Remaining := StopSeconds - (GetSimulationElapsedTime() - Start)
        if (Remaining > 0.0):
            Sleep(Remaining)

    # Catches anyone inside the catch radius and sends them back to the train (out until the next stop).
    WatchBeast(Lap:int, Size:float, Body:entity, Seconds:float)<suspends>:void =
        T0 := GetSimulationElapsedTime()
        Radius := CatchRadius * Size
        var CaughtCount:int = 0
        Solo := if (GetPlayspace().GetPlayers().Length = 1) then true else false
        var GraceUntil:float = 0.0
        var Path:float = 0.0
        var PrevPos:vector3 = Body.GetGlobalTransform().Translation
        var StillTicks:int = 0
        var StuckCount:int = 0
        loop:
            if (GameOver? or GetSimulationElapsedTime() - T0 >= Seconds):
                break
            Sleep(0.1)
            Pos := Body.GetGlobalTransform().Translation
            Step := Flat(Pos, PrevPos)
            set Path += Step
            set PrevPos = Pos
            var Closest:float = 100000.0
            for (P : GetPlayspace().GetPlayers(), Char := P.GetFortCharacter[], PlayerBody := Char.GetEntity[], not Held[P]?, GetSimulationElapsedTime() >= GraceUntil, not GameOver?):
                D := Flat(Pos, PlayerBody.GetGlobalTransform().Translation)
                if (D < Closest):
                    set Closest = D
                if (D <= Radius):
                    set CaughtCount += 1
                    Print("BT|CAUGHT lap={Lap} size={Size} after_s={GetSimulationElapsedTime() - T0} dist_cm={D} radius_cm={Radius}")
                    DropHalfSeeds(P)
                    CaughtMusic.Play(P)
                    if (set CaughtInRun[P] = true, set CaughtInStop[P] = true) {}
                    if (Solo?):
                        set LivesLeft -= 1
                        UpdateBars()
                        if (LivesLeft > 0):
                            Print("BT|LIFE lost lives_left={LivesLeft}")
                            if (Char.TeleportTo[V(-1500.0, StopLeft, 120.0), IdentityRotation()]) {}
                            set ResetBeast = true
                            set GraceUntil = GetSimulationElapsedTime() + 4.0
                            if (H := Huds[P]):
                                spawn{ H.ShowToast("CAUGHT!  {LivesLeft} life left\nYou dropped half your seeds") }
                        else:
                            EndRun(P, "solo_out_of_lives")
                    else:
                        Hold := V(-1500.0, StopLeft + HoldLeft, 120.0)
                        if (set Held[P] = true, Char.TeleportTo[Hold, IdentityRotation()]):
                            spawn{ WaitForRevive(P, Hold) }
                        Free := for (Q : GetPlayspace().GetPlayers(), not Held[Q]?) do Q
                        if (Free.Length = 0):
                            EndRun(P, "all_caught")
            # Stuck: under 50 cm/s for 3 s while someone it could chase is out of reach.
            if (Step < 5.0, Closest > Radius, Closest < 6000.0):
                set StillTicks += 1
            else:
                set StillTicks = 0
            if (StillTicks = 30):
                set StuckCount += 1
                Print("BT|STUCK lap={Lap} size={Size} at_s={GetSimulationElapsedTime() - T0} closest_cm={Closest}")
        Took := GetSimulationElapsedTime() - T0
        Speed := if (Took > 0.0) then Path / Took else 0.0
        Print("BT|BEASTEND lap={Lap} size={Size} caught={CaughtCount} avg_speed_cm_s={Speed} stuck={StuckCount}")

    Flat(A:vector3, B:vector3)<reads>:float =
        DF := A.Forward - B.Forward
        DL := A.Left - B.Left
        Sqrt(DF * DF + DL * DL)
