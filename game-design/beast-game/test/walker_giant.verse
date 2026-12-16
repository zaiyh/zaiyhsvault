# The Blender giant, built from rigid parts (Giant/SM_Giant_*) and walked by code, not by an NPC.
# Why: the NPC Scale Modifier is broken in play (Epic FORT-1143931) and custom NPC outfits are
# Experimental (can't publish). A giant this tall steps over things, so it needs no navmesh.
using { /Verse.org/Simulation }
using { /Verse.org/SceneGraph }
using { /Verse.org/SpatialMath }

# Leg layout in body space (cm), and each leg's gait offset: diagonal pairs step together.
GiantHipF<internal>:[]float = array{100.0, 100.0, -100.0, -100.0}
GiantHipL<internal>:[]float = array{90.0, -90.0, 90.0, -90.0}
GiantLegPhase<internal>:[]float = array{0.0, PiFloat, PiFloat, 0.0}
GiantThighLen<internal>:float = 360.0
# Body height: the 720 cm shin hangs from a knee that sits ~120 cm above the hips.
GiantBodyZ<internal>:float = 600.0

walker_giant := class:
    Root:entity
    Body:entity
    Thighs:[]entity
    Shins:[]entity
    # +1 or -1: which way this engine turns for a positive yaw / pitch (measured, not assumed).
    YawSign:float
    PitchSign:float
    var Pos:vector3 = vector3{}
    var Yaw:float = 0.0
    var Gait:float = 0.0

    # Turns toward Target, walks at Speed (cm/s) for Dt seconds and swings the legs.
    # Returns the distance moved this step.
    Step(Target:vector3, Speed:float, Dt:float):float =
        DF := Target.Forward - Pos.Forward
        DL := Target.Left - Pos.Left
        Dist := Sqrt(DF * DF + DL * DL)
        Want := YawSign * ArcTan(DL, DF) * 180.0 / PiFloat
        Turn := Clamp(WrapDeg(Want - Yaw), -60.0 * Dt, 60.0 * Dt)
        set Yaw = WrapDeg(Yaw + Turn)
        Facing := MakeRotationFromYawPitchRollDegrees(Yaw, 0.0, 0.0)
        Move := if (Dist > 150.0) then Min(Speed * Dt, Dist - 150.0) else 0.0
        set Pos = Pos + vector3{Forward := 1.0, Left := 0.0, Up := 0.0} * Facing * Move
        Root.SetGlobalTransform(transform{Translation := Pos, Rotation := Facing, Scale := One()})
        # One full step cycle per 340 cm walked (each foot sweeps ~170 cm).
        set Gait += Move / 340.0 * 2.0 * PiFloat
        Bob := 15.0 * Abs(Sin(2.0 * Gait))
        Body.SetLocalTransform(transform{Translation := vector3{Forward := 0.0, Left := 0.0, Up := GiantBodyZ + Bob}, Rotation := IdentityRotation(), Scale := One()})
        for (I -> Thigh : Thighs, Shin := Shins[I], HF := GiantHipF[I], HL := GiantHipL[I], Ph := GiantLegPhase[I]):
            P := Gait + Ph
            Out := ArcTan(HL, HF * 0.6) * 180.0 / PiFloat
            Fwd := if (HL > 0.0) then -1.0 else 1.0
            LegYaw := YawSign * (Out + Fwd * 14.0 * Sin(P))
            # The knee lifts while the leg swings forward, so the claw clears the ground.
            Lift := PitchSign * (20.0 + 14.0 * Max(0.0, Cos(P)))
            ThighRot := MakeRotationFromYawPitchRollDegrees(LegYaw, Lift, 0.0)
            Hip := vector3{Forward := HF, Left := HL, Up := GiantBodyZ + Bob}
            Thigh.SetLocalTransform(transform{Translation := Hip, Rotation := ThighRot, Scale := One()})
            Knee := Hip + vector3{Forward := GiantThighLen, Left := 0.0, Up := 0.0} * ThighRot
            Shin.SetLocalTransform(transform{Translation := Knee, Rotation := MakeRotationFromYawPitchRollDegrees(LegYaw, 0.0, 0.0), Scale := One()})
        Move

    One()<computes>:vector3 = vector3{Forward := 1.0, Left := 1.0, Up := 1.0}

    WrapDeg(A:float)<computes>:float =
        if (A > 180.0) then A - 360.0 else if (A < -180.0) then A + 360.0 else A

    Remove():void = Root.RemoveFromParent()

MakeWalkerGiant<internal>(Parent:entity, At:vector3):walker_giant =
    Root := entity{}
    Parent.AddEntities(array{Root})
    Root.AddComponents(array{transform_component{Entity := Root}})
    Body := entity{}
    Root.AddEntities(array{Body})
    Body.AddComponents(array{transform_component{Entity := Body}, Giant.SM_Giant_Body{Entity := Body}})
    Thighs := for (I := 0..3) do AddGiantThigh(Root)
    Shins := for (I := 0..3) do AddGiantShin(Root)
    YawTest := vector3{Forward := 1.0, Left := 0.0, Up := 0.0} * MakeRotationFromYawPitchRollDegrees(90.0, 0.0, 0.0)
    PitchTest := vector3{Forward := 1.0, Left := 0.0, Up := 0.0} * MakeRotationFromYawPitchRollDegrees(0.0, 20.0, 0.0)
    G := walker_giant:
        Root := Root
        Body := Body
        Thighs := Thighs
        Shins := Shins
        YawSign := if (YawTest.Left > 0.0) then 1.0 else -1.0
        PitchSign := if (PitchTest.Up > 0.0) then 1.0 else -1.0
    set G.Pos = At
    G.Step(At, 0.0, 0.0)
    G

AddGiantThigh<internal>(Root:entity):entity =
    E := entity{}
    Root.AddEntities(array{E})
    E.AddComponents(array{transform_component{Entity := E}, Giant.SM_Giant_Thigh{Entity := E}})
    E

AddGiantShin<internal>(Root:entity):entity =
    E := entity{}
    Root.AddEntities(array{E})
    E.AddComponents(array{transform_component{Entity := E}, Giant.SM_Giant_Shin{Entity := E}})
    E
