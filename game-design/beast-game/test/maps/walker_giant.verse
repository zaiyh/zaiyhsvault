# The beast (Blender giant2.py: Beast/SM_Beast_*), built from rigid parts and walked by code, not by an NPC.
# Why: the NPC Scale Modifier is broken in play (Epic FORT-1143931) and custom NPC outfits / skeletal animation are
# Experimental (can't publish). A giant this tall steps over things, so it needs no navmesh.
# Look: refs/beast-01 (skull, ribs, ropey limbs). Movement: refs/beast-video-01 (slow high-kneed stalk; near a
# player it lowers its body and tips its skull down to peer, then rises and walks on).
using { /Verse.org/Simulation }
using { /Verse.org/SceneGraph }
using { /Verse.org/SpatialMath }
using { /Verse.org/Random }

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
    # 1.0 = the big beast; under 1 = the indoor mini beast (SM_MiniBeast_*, modelled at exactly this scale). Every length,
    # stride and bob below is multiplied by it, so he walks the same way, just smaller (zaiyh 2026-12-18).
    Size:float = 1.0
    var Pos:vector3 = vector3{}
    var Yaw:float = 0.0
    var Gait:float = 0.0
    # 0 = standing tall, 1 = lowered to peer at a player.
    var Crouch:float = 0.0
    # 0 = slow stalk, 1 = full chase: leans in, longer and higher steps, arms out to grab. Eased, never a snap.
    var Run:float = 0.0
    var WantRun:float = 0.0
    # Goes up by one each time a pair of feet lands (for footstep sounds).
    var Steps:int = 0
    var Clock:float = 0.0
    # Hidden = parked deep under the map (slow reveal); Pos and the brain keep working.
    var Hidden:logic = false
    # Multi-floor maps: he follows his target's height (up and down stairs). Off = stays on the ground as before.
    var Climb:logic = false
    # Scary-not-goofy pass (zaiyh 2026-12-18, research-scary-animation.md):
    # the head holds still, then snaps (fast) to a new spot or to LookAt; the body turns after it.
    var LookAt:?vector3 = false
    var HeadLook:float = 0.0
    var HeadRoll:float = 0.0
    var AimLook:float = 0.0
    var AimRoll:float = 0.0
    var NextGlance:float = 0.0
    # Grab wind-up: 1 = reared back, chest up, arms high (the game sets WantRear for ~0.3 s before a catch).
    var Rear:float = 0.0
    var WantRear:float = 0.0

    # Snap the head to this spot now (a noise, a player).
    Glance(At:vector3):void =
        set LookAt = option{At}
        set NextGlance = 0.0

    # Turns toward Target, walks at Speed (cm/s) for Dt seconds and poses the body. Returns the distance moved.
    Step(Target:vector3, Speed:float, Dt:float):float =
        DF := Target.Forward - Pos.Forward
        DL := Target.Left - Pos.Left
        Dist := Sqrt(DF * DF + DL * DL)
        Want := YawSign * ArcTan(DL, DF) * 180.0 / PiFloat
        set Run = Run + Clamp(WantRun - Run, -0.8 * Dt, 1.6 * Dt)
        TurnRate := 45.0 + 75.0 * Run
        Turn := Clamp(WrapDeg(Want - Yaw), -TurnRate * Dt, TurnRate * Dt)
        set Yaw = WrapDeg(Yaw + Turn)
        Facing := MakeRotationFromYawPitchRollDegrees(Yaw, 0.0, 0.0)
        Move := if (Dist > 150.0) then Min(Speed * Dt, Dist - 150.0) else 0.0
        set Pos = Pos + vector3{Forward := 1.0, Left := 0.0, Up := 0.0} * Facing * Move
        if (Climb?, Dist > 1.0):                                         # rise or drop in step with the distance walked (stairs)
            set Pos = Pos + vector3{Forward := 0.0, Left := 0.0, Up := (Target.Up - Pos.Up) * Min(1.0, Move / Dist)}
        Pose(Move, Dt, ?WantCrouch := if (Dist < 600.0, WantRun < 0.5) then 1.0 else 0.0)
        Move

    # Poses every part for a step of Move cm at the current Pos and Yaw. WantCrouch 1 = sinks down to peer at something.
    Pose(Move:float, Dt:float, ?WantCrouch:float = 0.0):void =
        set Clock += Dt
        Facing := MakeRotationFromYawPitchRollDegrees(Yaw, 0.0, 0.0)
        Root.SetGlobalTransform(transform{Translation := Pos + V(0.0, 0.0, if (Hidden?) then -6000.0 else 0.0), Rotation := Facing, Scale := One()})
        # Close to its target it sinks down to peer; walking away it rises again (about 1.5 s either way).
        set Crouch = Crouch + Clamp(WantCrouch - Crouch, -0.7 * Dt, 0.7 * Dt)
        # One full step cycle per 420 cm walked.
        Before := Gait
        set Gait += Move / ((420.0 + 300.0 * Run) * Size) * 2.0 * PiFloat
        if (Floor[Gait / PiFloat] <> Floor[Before / PiFloat]):
            set Steps += 1
        # Heavy footfalls, no bounce: on each landing the body sinks fast (first 15% of the step), then rises slowly.
        # T = 0..1 through the current step; it restarts exactly when Steps counts a landing.
        T := (ArcTan(-Sin(2.0 * Gait), -Cos(2.0 * Gait)) + PiFloat) / (2.0 * PiFloat)
        Sink := if (T < 0.15) then T / 0.15 else (1.0 - (T - 0.15) / 0.85) * (1.0 - (T - 0.15) / 0.85)
        Bob := Size * (-(10.0 + 18.0 * Run) * Sink + 3.0 * Sin(Clock * 1.1))
        set Rear = Rear + Clamp(WantRear - Rear, -6.0 * Dt, 4.0 * Dt)
        BodyZ := Size * (BeastBodyZ - BeastCrouchCm * Crouch - 70.0 * Run) + Bob
        BodyRot := MakeRotationFromYawPitchRollDegrees(YawSign * 4.0 * Sin(Gait), -PitchSign * (3.0 + 11.0 * Run + 5.0 * Crouch - 18.0 * Rear), (3.0 + 4.0 * Run) * Sin(Gait))
        # Hidden 60 m under the map nobody can see the limbs: skip their 14 moves (server + network work, 2026-12-18).
        if (not Hidden?):
            BodyAt := V(0.0, 0.0, BodyZ)
            Body.SetLocalTransform(transform{Translation := BodyAt, Rotation := BodyRot, Scale := One()})
            # Skull: tipped down more as it lowers, with a slow sway while it walks.
            # Standing still it looks around; running it locks on and shakes.
            # Held glances: pick a spot, hold 1-3 s (0.3-0.6 s chasing), snap there at ~450 deg/s. Peering tips the skull
            # sideways (up to 55 deg). Running adds the old locked-on shake.
            if (Clock >= NextGlance):
                set NextGlance = Clock + (if (Run > 0.5) then GetRandomFloat(0.3, 0.6) else GetRandomFloat(1.0, 3.0))
                if (At := LookAt?):
                    Want := YawSign * ArcTan(At.Left - Pos.Left, At.Forward - Pos.Forward) * 180.0 / PiFloat
                    set AimLook = Clamp(YawSign * WrapDeg(Want - Yaw), -70.0, 70.0)
                else:
                    set AimLook = (1.0 - Run) * GetRandomFloat(-35.0, 35.0)
                set AimRoll = (1.0 - Run) * (GetRandomFloat(-12.0, 12.0) + Crouch * (if (GetRandomInt(0, 1) = 0) then -43.0 else 43.0))
            set HeadLook = HeadLook + Clamp(AimLook - HeadLook, -450.0 * Dt, 450.0 * Dt)
            set HeadRoll = HeadRoll + Clamp(AimRoll - HeadRoll, -300.0 * Dt, 300.0 * Dt)
            Look := HeadLook + Run * 4.0 * Sin(Clock * 23.0)
            Tilt := HeadRoll + Run * 5.0 * Sin(Clock * 17.0)
            HeadRot := MakeRotationFromYawPitchRollDegrees(YawSign * Look, -PitchSign * (8.0 + 30.0 * Crouch + 6.0 * Run), Tilt)
            Head.SetLocalTransform(transform{Translation := BodyAt + V(BeastNeckF * Size, 0.0, BeastNeckU * Size) * BodyRot, Rotation := HeadRot, Scale := One()})
            for (I -> Upper : Uppers, Lower := Lowers[I], SF := BeastSockF[I], SL := BeastSockL[I], SU := BeastSockU[I], BaseYaw := BeastYaw[I], Ph := BeastPhase[I], Len := BeastUpper[I], Reach := BeastReach[I]):
                P := Gait + Ph
                Fwd := if (BaseYaw > 0.0) then -1.0 else 1.0
                Reaching := if (I >= 4) then Max(Run, Rear) else 0.0
                LimbYaw := YawSign * (BaseYaw * (1.0 - 0.6 * Reaching) + Fwd * (14.0 + 12.0 * Run) * Sin(P))
                Hip := BodyAt + V(SF * Size, SL * Size, SU * Size) * BodyRot
                # Knee angle that puts the foot on the ground, plus a lift while the foot swings forward.
                S := Clamp((Reach - Hip.Up / Size) / Len, -0.95, 0.95)
                Plant := ArcTan(S, Sqrt(1.0 - S * S)) * 180.0 / PiFloat
                OnFoot := Plant + (9.0 + 17.0 * Run) * Max(0.0, Cos(P))
                Grab := 12.0 + 14.0 * Sin(P)
                Lift := PitchSign * (OnFoot * (1.0 - Reaching) + Grab * Reaching + (if (I >= 4) then 35.0 * Rear else 0.0))   # wind-up: arms high
                UpperRot := MakeRotationFromYawPitchRollDegrees(LimbYaw, Lift, 0.0)
                Upper.SetLocalTransform(transform{Translation := Hip, Rotation := UpperRot, Scale := One()})
                Knee := Hip + V(Len * Size, 0.0, 0.0) * UpperRot
                Lower.SetLocalTransform(transform{Translation := Knee, Rotation := MakeRotationFromYawPitchRollDegrees(LimbYaw, PitchSign * (Reaching * (48.0 + 10.0 * Sin(P)) - (1.0 - Reaching) * (4.0 + 12.0 * Run) * Max(0.0, Cos(P))), 0.0), Scale := One()})

    One()<computes>:vector3 = vector3{Forward := 1.0, Left := 1.0, Up := 1.0}
    V(F:float, L:float, U:float)<computes>:vector3 = vector3{Forward := F, Left := L, Up := U}

    WrapDeg(A:float)<computes>:float =
        if (A > 180.0) then A - 360.0 else if (A < -180.0) then A + 360.0 else A

    Remove():void = Root.RemoveFromParent()

MakeWalkerGiant<internal>(Parent:entity, At:vector3, ?Size:float = 1.0):walker_giant =
    Root := entity{}
    Parent.AddEntities(array{Root})
    Root.AddComponents(array{transform_component{Entity := Root}})
    Mini := if (Size < 1.0) then true else false
    Body := AddBeastPart(Root, 0, Mini)
    Head := AddBeastPart(Root, 1, Mini)
    Uppers := for (I := 0..5) do AddBeastPart(Root, if (I < 4) then 2 else 4, Mini)
    Lowers := for (I := 0..5) do AddBeastPart(Root, if (I < 4) then 3 else 5, Mini)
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
        Size := Size
    set G.Pos = At
    G.Step(At, 0.0, 0.0)
    G

# 0 torso, 1 head, 2 thigh, 3 shin, 4 upper arm, 5 forearm.
AddBeastPart<internal>(Root:entity, Kind:int, Mini:logic):entity =
    E := entity{}
    Root.AddEntities(array{E})
    T := transform_component{Entity := E}
    if (Mini?):
        if (Kind = 0) then E.AddComponents(array{T, Beast.SM_MiniBeast_Torso{Entity := E}})
        else if (Kind = 1) then E.AddComponents(array{T, Beast.SM_MiniBeast_Head{Entity := E}})
        else if (Kind = 2) then E.AddComponents(array{T, Beast.SM_MiniBeast_Thigh{Entity := E}})
        else if (Kind = 3) then E.AddComponents(array{T, Beast.SM_MiniBeast_Shin{Entity := E}})
        else if (Kind = 4) then E.AddComponents(array{T, Beast.SM_MiniBeast_UpperArm{Entity := E}})
        else E.AddComponents(array{T, Beast.SM_MiniBeast_Forearm{Entity := E}})
    else if (Kind = 0):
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
