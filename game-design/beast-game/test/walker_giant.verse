# The beast (Blender giant2.py: Beast/SM_Beast_*), built from rigid parts and walked by code, not by an NPC.
# Why: the NPC Scale Modifier is broken in play (Epic FORT-1143931) and custom NPC outfits / skeletal animation are
# Experimental (can't publish). A giant this tall steps over things, so it needs no navmesh.
# Look: refs/beast-01 (skull, ribs, ropey limbs). Movement: refs/beast-video-01 (slow high-kneed stalk; near a
# player it lowers its body and tips its skull down to peer, then rises and walks on).
using { /Verse.org/Simulation }
using { /Verse.org/SceneGraph }
using { /Verse.org/SpatialMath }

# Limbs 0-3 legs (front L/R, back L/R), 4-5 arms. Sockets in the torso's frame (cm), from blender/out2/attach.json.
BeastSockF<internal>:[]float = array{-48.28, -48.28, -132.44, -132.44, 81.81, 81.81}
BeastSockL<internal>:[]float = array{85.0, -85.0, 75.0, -75.0, 75.0, -75.0}
BeastSockU<internal>:[]float = array{-37.0, -37.0, -70.42, -70.42, 37.84, 37.84}
# Which way each limb points out from the body (deg, + = toward Left) and its gait offset (diagonals together).
BeastYaw<internal>:[]float = array{70.0, -70.0, 125.0, -125.0, 40.0, -40.0}
BeastPhase<internal>:[]float = array{0.0, PiFloat, PiFloat, 0.0, PiFloat, 0.0}
# Upper part length (hip->knee) and lower part reach (knee->ground), cm.
BeastUpper<internal>:[]float = array{320.0, 320.0, 320.0, 320.0, 300.0, 300.0}
BeastReach<internal>:[]float = array{670.0, 670.0, 670.0, 670.0, 515.0, 515.0}
BeastNeckF<internal>:float = 138.08
BeastNeckU<internal>:float = 113.06
BeastBodyZ<internal>:float = 420.0
BeastCrouchCm<internal>:float = 140.0

walker_giant := class:
    Root:entity
    Body:entity
    Head:entity
    Uppers:[]entity
    Lowers:[]entity
    # +1 or -1: which way this engine turns for a positive yaw / pitch (measured, not assumed).
    YawSign:float
    PitchSign:float
    var Pos:vector3 = vector3{}
    var Yaw:float = 0.0
    var Gait:float = 0.0
    # 0 = standing tall, 1 = lowered to peer at a player.
    var Crouch:float = 0.0

    # Turns toward Target, walks at Speed (cm/s) for Dt seconds and poses the body. Returns the distance moved.
    Step(Target:vector3, Speed:float, Dt:float):float =
        DF := Target.Forward - Pos.Forward
        DL := Target.Left - Pos.Left
        Dist := Sqrt(DF * DF + DL * DL)
        Want := YawSign * ArcTan(DL, DF) * 180.0 / PiFloat
        Turn := Clamp(WrapDeg(Want - Yaw), -45.0 * Dt, 45.0 * Dt)
        set Yaw = WrapDeg(Yaw + Turn)
        Facing := MakeRotationFromYawPitchRollDegrees(Yaw, 0.0, 0.0)
        Move := if (Dist > 150.0) then Min(Speed * Dt, Dist - 150.0) else 0.0
        set Pos = Pos + vector3{Forward := 1.0, Left := 0.0, Up := 0.0} * Facing * Move
        Root.SetGlobalTransform(transform{Translation := Pos, Rotation := Facing, Scale := One()})
        # Close to its target it sinks down to peer; walking away it rises again (about 1.5 s either way).
        WantCrouch := if (Dist < 600.0) then 1.0 else 0.0
        set Crouch = Crouch + Clamp(WantCrouch - Crouch, -0.7 * Dt, 0.7 * Dt)
        # One full step cycle per 420 cm walked.
        set Gait += Move / 420.0 * 2.0 * PiFloat
        Bob := 12.0 * Abs(Sin(2.0 * Gait))
        BodyZ := BeastBodyZ - BeastCrouchCm * Crouch + Bob
        Body.SetLocalTransform(transform{Translation := V(0.0, 0.0, BodyZ), Rotation := IdentityRotation(), Scale := One()})
        # Skull: tipped down more as it lowers, with a slow sway while it walks.
        HeadRot := MakeRotationFromYawPitchRollDegrees(YawSign * 6.0 * Sin(Gait), -PitchSign * (8.0 + 30.0 * Crouch), 0.0)
        Head.SetLocalTransform(transform{Translation := V(BeastNeckF, 0.0, BodyZ + BeastNeckU), Rotation := HeadRot, Scale := One()})
        for (I -> Upper : Uppers, Lower := Lowers[I], SF := BeastSockF[I], SL := BeastSockL[I], SU := BeastSockU[I], BaseYaw := BeastYaw[I], Ph := BeastPhase[I], Len := BeastUpper[I], Reach := BeastReach[I]):
            P := Gait + Ph
            Fwd := if (BaseYaw > 0.0) then -1.0 else 1.0
            LimbYaw := YawSign * (BaseYaw + Fwd * 14.0 * Sin(P))
            Hip := V(SF, SL, BodyZ + SU)
            # Knee angle that puts the foot on the ground, plus a lift while the foot swings forward.
            S := Clamp((Reach - Hip.Up) / Len, -0.95, 0.95)
            Plant := ArcTan(S, Sqrt(1.0 - S * S)) * 180.0 / PiFloat
            Lift := PitchSign * (Plant + 9.0 * Max(0.0, Cos(P)))
            UpperRot := MakeRotationFromYawPitchRollDegrees(LimbYaw, Lift, 0.0)
            Upper.SetLocalTransform(transform{Translation := Hip, Rotation := UpperRot, Scale := One()})
            Knee := Hip + V(Len, 0.0, 0.0) * UpperRot
            Lower.SetLocalTransform(transform{Translation := Knee, Rotation := MakeRotationFromYawPitchRollDegrees(LimbYaw, 0.0, 0.0), Scale := One()})
        Move

    One()<computes>:vector3 = vector3{Forward := 1.0, Left := 1.0, Up := 1.0}
    V(F:float, L:float, U:float)<computes>:vector3 = vector3{Forward := F, Left := L, Up := U}

    WrapDeg(A:float)<computes>:float =
        if (A > 180.0) then A - 360.0 else if (A < -180.0) then A + 360.0 else A

    Remove():void = Root.RemoveFromParent()

MakeWalkerGiant<internal>(Parent:entity, At:vector3):walker_giant =
    Root := entity{}
    Parent.AddEntities(array{Root})
    Root.AddComponents(array{transform_component{Entity := Root}})
    Body := AddBeastPart(Root, 0)
    Head := AddBeastPart(Root, 1)
    Uppers := for (I := 0..5) do AddBeastPart(Root, if (I < 4) then 2 else 4)
    Lowers := for (I := 0..5) do AddBeastPart(Root, if (I < 4) then 3 else 5)
    YawTest := vector3{Forward := 1.0, Left := 0.0, Up := 0.0} * MakeRotationFromYawPitchRollDegrees(90.0, 0.0, 0.0)
    PitchTest := vector3{Forward := 1.0, Left := 0.0, Up := 0.0} * MakeRotationFromYawPitchRollDegrees(0.0, 20.0, 0.0)
    G := walker_giant:
        Root := Root
        Body := Body
        Head := Head
        Uppers := Uppers
        Lowers := Lowers
        YawSign := if (YawTest.Left > 0.0) then 1.0 else -1.0
        PitchSign := if (PitchTest.Up > 0.0) then 1.0 else -1.0
    set G.Pos = At
    G.Step(At, 0.0, 0.0)
    G

# 0 torso, 1 head, 2 thigh, 3 shin, 4 upper arm, 5 forearm.
AddBeastPart<internal>(Root:entity, Kind:int):entity =
    E := entity{}
    Root.AddEntities(array{E})
    T := transform_component{Entity := E}
    if (Kind = 0):
        E.AddComponents(array{T, Beast.SM_Beast_Torso{Entity := E}})
    else if (Kind = 1):
        E.AddComponents(array{T, Beast.SM_Beast_Head{Entity := E}})
    else if (Kind = 2):
        E.AddComponents(array{T, Beast.SM_Beast_Thigh{Entity := E}})
    else if (Kind = 3):
        E.AddComponents(array{T, Beast.SM_Beast_Shin{Entity := E}})
    else if (Kind = 4):
        E.AddComponents(array{T, Beast.SM_Beast_UpperArm{Entity := E}})
    else:
        E.AddComponents(array{T, Beast.SM_Beast_Forearm{Entity := E}})
    E
