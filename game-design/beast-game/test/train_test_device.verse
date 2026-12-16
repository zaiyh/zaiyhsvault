# Grey-block proof test for the beast train. Throwaway code.
# Tests: 1) still train with scenery looping past, 4) teleporting, 5) saved seeds.
using { /Fortnite.com/Devices }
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
    StopSeconds:float = 25.0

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
            Sleep(3.0)
            var Lap:int = 0
            loop:
                set Lap += 1
                MoveAll("TRAIN", Lap, V(TrainForward, TrainLeft, TrainUp + 120.0))
                WatchRide(Lap)
                MoveAll("STOP", Lap, V(-1500.0, StopLeft, 120.0))
                AddSeed()
                Sleep(StopSeconds)
        else:
            Print("BT|FAIL no simulation entity")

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

    LoadSeeds():void =
        for (P : GetPlayspace().GetPlayers()):
            if (Old := BTSeeds[P]):
                Print("BT|SEEDS loaded={Old}")
            else:
                Print("BT|SEEDS new player")
                if (set BTSeeds[P] = 0) {}

    AddSeed():void =
        for (P : GetPlayspace().GetPlayers()):
            if (Old := BTSeeds[P], set BTSeeds[P] = Old + 1):
                Print("BT|SEEDS now={Old + 1}")
