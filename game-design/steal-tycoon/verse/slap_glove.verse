# Floating slap glove (zaiyh 2026-12-21, like the glove at 1:24 of his Steal a Brainrot video): it rides in the air at
# the player's right side, never on the hand. Slap() winds up, shoots out in front, sweeps across and springs back.
using { /Verse.org/SceneGraph }
using { /Verse.org/SceneGraph/KeyframedMovement }
using { /Verse.org/Simulation }
using { /Verse.org/SpatialMath }
using { /Verse.org/Colors }
using { /Fortnite.com/Characters }

# The slap as poses the paw flows through (zaiyh 2026-12-21: the first version, a spin in place, was "too stiff and barely extends").
# Preview any change with blender/slap_preview.py, which reads these rows. Row = seconds, then:
# cm Right, cm Up, cm Forward, Turn (degrees forward from fingers-right), Tilt (fingers down), Twist (wrist), Size, Stretch (finger length)
slap_key := struct<computes>{At:float, Pose:[]float}
SlapKeys:[]slap_key = array{
    slap_key{At := 0.00, Pose := array{75.0, -5.0, 10.0, 0.0, 0.0, 0.0, 1.0, 1.0}},
    slap_key{At := 0.10, Pose := array{122.0, 28.0, -45.0, -45.0, -12.0, -18.0, 1.0, 0.85}},
    slap_key{At := 0.19, Pose := array{95.0, 25.0, 175.0, 30.0, -14.0, -8.0, 1.65, 1.3}},
    slap_key{At := 0.26, Pose := array{45.0, 18.0, 205.0, 115.0, -10.0, 8.0, 1.85, 1.1}},
    slap_key{At := 0.34, Pose := array{20.0, 5.0, 195.0, 160.0, 4.0, 22.0, 1.8, 0.95}},
    slap_key{At := 0.50, Pose := array{50.0, -28.0, 85.0, 60.0, 8.0, 10.0, 1.2, 0.92}},
    slap_key{At := 0.64, Pose := array{90.0, 4.0, 0.0, -15.0, -5.0, -7.0, 0.96, 1.05}},
    slap_key{At := 0.78, Pose := array{75.0, -5.0, 10.0, 0.0, 0.0, 0.0, 1.0, 1.0}}}
SlapHitAt:float = 0.22    # when the paw reaches the other player

KeySlope(I:int, N:int)<transacts>:float =
    if (P := SlapKeys[I - 1], Q := SlapKeys[I + 1], A := P.Pose[N], B := Q.Pose[N]) then (B - A) / (Q.At - P.At) else 0.0
# Smooth curve through the rows, so the paw never stops dead at a pose.
SlapPose(Age:float)<transacts>:[]float =
    var I:int = 0
    for (K -> Key : SlapKeys, K < SlapKeys.Length - 1, Key.At <= Age) do set I = K
    if (A := SlapKeys[I], B := SlapKeys[I + 1]):
        H := B.At - A.At
        U := Clamp((Age - A.At) / H, 0.0, 1.0)
        V := 1.0 - U
        for (N -> PA : A.Pose, PB := B.Pose[N]):
            PA * (1.0 + 2.0 * U) * V * V + PB * (3.0 - 2.0 * U) * U * U + (KeySlope(I, N) * V - KeySlope(I + 1, N) * U) * H * U * V
    else:
        array{}

# The hands (zaiyh 2026-12-22): 0 slime (free), then the Item Shop's Frozen, Void, Demon and Spiral. Meshes: blender/hands.py.
HandMesh(Id:int, E:entity):mesh_component =
    if (Id = 1) then Props.SM_Hand_Frozen{Entity := E, Collidable := false, Queryable := false}   # else it shoves its own player
    else if (Id = 2) then Props.SM_Hand_Void{Entity := E, Collidable := false, Queryable := false}
    else if (Id = 3) then Props.SM_Hand_Demon{Entity := E, Collidable := false, Queryable := false}
    else if (Id = 4) then Props.SM_Hand_Spiral{Entity := E, Collidable := false, Queryable := false}
    else Props.SM_SlapPaw{Entity := E, Collidable := false, Queryable := false}

# Smooth slap (zaiyh 2026-12-22: "too low of FPS"). Moving the paw from code only updates it ~30 times a second, so the swing is now
# handed to the engine as a path (keyframed movement) that it draws on every frame. Each joint does ONE thing (slide / turn / tilt /
# twist + size), so the order rotations are added in can't matter. A short hidden check at the start (SmoothWorks) makes sure the
# path stays with a moving parent; if it doesn't, the old way (Pose, every tick) takes over. Look for "ML slap: smooth" in the log.
JointAt(Joint:int, K:[]float):transform =
    var T:transform = transform{}
    if (Right := K[0], Up := K[1], Fwd := K[2], Turn := K[3], Tilt := K[4], Twist := K[5], Size := K[6], Stretch := K[7]):
        set T = case (Joint):
            0 => transform{Translation := vector3{Left := -Right, Up := Up, Forward := Fwd}}
            1 => transform{Rotation := MakeRotationFromEulerDegrees(0.0, Turn - 90.0, 0.0)}
            2 => transform{Rotation := MakeRotationFromEulerDegrees(Tilt, 0.0, 0.0)}
            _ => transform{Rotation := MakeRotationFromEulerDegrees(0.0, 0.0, Twist), Scale := vector3{Left := Size, Up := Size, Forward := Size * Stretch}}
    T
# The same joint's change from pose A to pose B.
JointStep(Joint:int, A:[]float, B:[]float, Secs:float):keyframed_movement_delta =
    D := for (N -> V : B, Was := A[N]) do V - Was
    var T:transform = transform{Scale := vector3{Left := 0.0, Up := 0.0, Forward := 0.0}}
    if (Right := D[0], Up := D[1], Fwd := D[2], Turn := D[3], Tilt := D[4], Twist := D[5], S0 := A[6], S1 := B[6], L0 := A[7], L1 := B[7]):
        Zero := vector3{Left := 0.0, Up := 0.0, Forward := 0.0}
        set T = case (Joint):
            0 => transform{Translation := vector3{Left := -Right, Up := Up, Forward := Fwd}, Scale := Zero}
            1 => transform{Rotation := MakeRotationFromEulerDegrees(0.0, Turn, 0.0), Scale := Zero}
            2 => transform{Rotation := MakeRotationFromEulerDegrees(Tilt, 0.0, 0.0), Scale := Zero}
            _ => transform{Rotation := MakeRotationFromEulerDegrees(0.0, 0.0, Twist), Scale := vector3{Left := S1 - S0, Up := S1 - S0, Forward := S1 * L1 - S0 * L0}}
    keyframed_movement_delta{Transform := T, Duration := Secs, Easing := linear_easing_function{}}

# A loose idle sway, 4 seconds long so it loops without a jump.
IdlePose(Age:float)<transacts>:[]float =
    W := PiFloat * 0.5
    array{75.0, -5.0 + 6.0 * Sin(Age * W * 2.0), 10.0, 6.0 * Sin(Age * W), 5.0 * Sin(Age * W + 0.6), 7.0 * Sin(Age * W * 2.0 + 1.0), 1.0, 1.0}
SlapSecs:float = 0.78
PathStep:float = 0.02
IdleStep:float = 0.2

# The hidden parent of SmoothWorks walks and turns through these spots, far under the map.
CheckSpot(N:float):transform = transform{Translation := vector3{Left := N * 40.0, Up := -4000.0, Forward := N * 60.0}, Rotation := MakeRotationFromEulerDegrees(0.0, 70.0 + N * 9.0, 0.0)}

slap_glove := class:
    Char:fort_character
    Anchor:entity       # sits on the character
    Joints:[]entity     # slide > turn > tilt > twist, each inside the one before
    Moves:[]keyframed_movement_component
    var Hand:entity     # the mesh, inside the last joint
    var Mesh:mesh_component
    var HandId:int = 0
    var Out:logic = true
    var SlapAge:float = 10.0
    var Smooth:logic = false

    Show(On:logic):void =
        set Out = On
        if (On?) then Mesh.Enable() else Mesh.Disable()

    Wear(Id:int):void =
        if (Id <> HandId, Wrist := Joints[3]):
            Hand.RemoveFromParent()
            New := entity{}
            M := HandMesh(Id, New)
            New.AddComponents(array{M})
            Wrist.AddEntities(array{New})
            set Hand = New
            set Mesh = M
            set HandId = Id
            Show(Out)

    Slap():void =
        set SlapAge = 0.0
        if (Smooth?):
            Steps := if (N := Round[SlapSecs / PathStep]) then N else 39
            Follow(for (I := 0..Steps) do SlapPose(I * PathStep), PathStep, oneshot_keyframed_movement_playback_mode{})

    Idle():void =
        Follow(for (I := 0..20) do IdlePose(I * IdleStep), IdleStep, loop_keyframed_movement_playback_mode{})

    # Every joint jumps to the first pose, then the engine plays the rest.
    Follow(Poses:[][]float, Secs:float, Mode:keyframed_movement_playback_mode):void =
        for (J -> Move : Moves, E := Joints[J], First := Poses[0]):
            if (Move.IsPlaying[]) then Move.Stop()
            E.SetLocalTransform(JointAt(J, First))
            Move.SetKeyframes(for (I -> B : Poses, A := Poses[I - 1]) do JointStep(J, A, B, Secs), Mode)
        for (Move : Moves) do Move.Play()

    # Hidden check: a child on a path inside a parent that is itself moving must end up exactly 100 cm along ITS OWN axis.
    SmoothWorks(Sim:entity)<suspends>:logic =
        Kid := entity{}
        Move := keyframed_movement_component{Entity := Kid}
        Kid.AddComponents(array{Move})
        Par := entity{}
        Par.AddEntities(array{Kid})
        Sim.AddEntities(array{Par})
        Par.SetGlobalTransform(CheckSpot(0.0))
        Kid.SetLocalTransform(transform{Translation := vector3{Left := -75.0, Up := 0.0, Forward := 10.0}})
        Sleep(0.1)
        Move.SetKeyframes(for (I := 1..10) do keyframed_movement_delta{Transform := transform{Translation := vector3{Left := 0.0, Up := 0.0, Forward := 10.0}, Scale := vector3{Left := 0.0, Up := 0.0, Forward := 0.0}}, Duration := 0.04, Easing := linear_easing_function{}}, oneshot_keyframed_movement_playback_mode{})
        Move.Play()
        for (N := 1..10):
            Sleep(0.06)
            Par.SetGlobalTransform(CheckSpot(N * 1.0))
        End := Kid.GetLocalTransform()
        Off := Distance(End.Translation, vector3{Left := -75.0, Up := 0.0, Forward := 110.0})
        Grew := Abs(End.Scale.Forward - 1.0)
        Par.RemoveFromParent()
        Good := if (Off < 8.0, Grew < 0.05) then true else false
        Print("ML slap: smooth {if (Good?) then "ON" else "off, using the old way"} (off by {Off} cm, size {End.Scale.Forward})")
        Good

    # Runs until the character is gone. The anchor is a child of the character; if that doesn't carry it along
    # (unproven until a session, no Epic example), it switches to moving the anchor itself every tick.
    Run(P:player)<suspends>:void =
        Probe := vector3{Left := 0.0, Up := 0.0, Forward := 100.0}   # off-centre, so it catches turning as well as moving
        var Loose:logic = if (Body := Char.GetEntity[]) then false else true
        if (Body := Char.GetEntity[]):
            Body.AddEntities(array{Anchor})
            Anchor.SetGlobalTransform(CharPlace(Char))
        else if (Sim := P.GetSimulationEntity[]):
            Sim.AddEntities(array{Anchor})
        for (J -> E : Joints) do E.SetLocalTransform(JointAt(J, IdlePose(0.0)))
        if (Sim := P.GetSimulationEntity[]):
            Works := SmoothWorks(Sim)
            set Smooth = Works
            if (Works?) then Idle()
        var Prev:float = GetSimulationElapsedTime()
        var Age:float = 0.0
        var Apart:float = 0.0
        var NextLook:float = 0.0
        var Told:logic = false
        loop:
            if (not Char.IsActive[]) then break
            Now := GetSimulationElapsedTime()
            Dt := Now - Prev
            set Prev = Now
            set Age += Dt
            Was := SlapAge
            set SlapAge += Dt
            if (Loose?):
                Anchor.SetGlobalTransform(CharPlace(Char))
            else if (Age >= NextLook):   # four looks a second find a loose glove just as well as one every server step
                set NextLook = Age + 0.25
                Gap := Distance(Probe * Anchor.GetGlobalTransform(), Probe * CharPlace(Char))
                set Apart = if (Gap > 100.0) then Apart + 0.25 else 0.0
                if (Apart > 0.5, Sim := P.GetSimulationEntity[]):
                    Print("ML slap: glove did not follow the character (gap {Gap} cm), moving it by hand")
                    set Loose = true
                    Sim.AddEntities(array{Anchor})
                else if (Age > 10.0, not Told?):
                    set Told = true
                    Print("ML slap: glove attached, gap {Gap} cm")
            if (Smooth?):
                if (Was < SlapSecs + 0.05, SlapAge >= SlapSecs + 0.05) then Idle()
            else:
                Pose := if (SlapAge < SlapSecs) then SlapPose(SlapAge) else IdlePose(Age)
                for (J -> E : Joints) do E.SetLocalTransform(JointAt(J, Pose))
            Sleep(0.0)
        Anchor.RemoveFromParent()

MakeSlapGlove(FC:fort_character, Id:int):slap_glove =
    Joints := for (J := 0..3) do entity{}
    Moves := for (E : Joints):
        M := keyframed_movement_component{Entity := E}
        E.AddComponents(array{M})
        M
    for (J -> E : Joints, In := Joints[J + 1]) do E.AddEntities(array{In})
    Hand := entity{}
    Mesh := HandMesh(Id, Hand)
    Hand.AddComponents(array{Mesh})
    if (Wrist := Joints[3]) then Wrist.AddEntities(array{Hand})
    Root := entity{}
    if (First := Joints[0]) then Root.AddEntities(array{First})
    slap_glove{Char := FC, Anchor := Root, Joints := Joints, Moves := Moves, Hand := Hand, Mesh := Mesh, HandId := Id}

# Goo burst where a slap lands: yellow-lime, because plain green vanished against the grass. The stun turret uses it in blue.
SlapSplat(P:player, At:vector3, ?Tint:color = MakeColorFromSRGB(0.9, 1.0, 0.15), ?Size:float = 1.0)<suspends>:void =
    if (Sim := P.GetSimulationEntity[]):
        E := entity{}
        E.AddComponents(array{FX.NS_FX_Burst{Entity := E, Color := Tint}})
        Sim.AddEntities(array{E})
        E.SetGlobalTransform(transform{Translation := At, Scale := vector3{Left := Size, Up := Size, Forward := Size}})
        Sleep(2.0)
        E.RemoveFromParent()

# Pale smoke where a Ghost Cloak player vanishes or comes back.
GhostPuff(P:player, At:vector3)<suspends>:void =
    if (Sim := P.GetSimulationEntity[]):
        E := entity{}
        Smoke := FX.NS_Trait_Demon{Entity := E, Color := MakeColorFromSRGB(0.6, 0.55, 0.85)}
        E.AddComponents(array{Smoke})
        Sim.AddEntities(array{E})
        E.SetGlobalTransform(transform{Translation := At})
        Sleep(0.6)
        Smoke.Stop()   # the puffs already out drift off by themselves
        Sleep(2.0)
        E.RemoveFromParent()

# Big floating orbs while a wave or an event is on (wave_show.verse), in the shape of the closest monster effect.
show_orbs := class:
    Holder:entity
    Fx:particle_system_component

StartOrbs(P:player, At:vector3, Look:int, Tint:color):?show_orbs =
    if (Sim := P.GetSimulationEntity[]):
        E := entity{}
        Fx:particle_system_component =
            if (Look = 2) then FX.NS_Trait_Bubbling{Entity := E, Color := Tint}
            else if (Look = 3) then FX.NS_Trait_Demon{Entity := E, Color := Tint}
            else if (Look = 5) then FX.NS_Trait_Electrified{Entity := E, Color := Tint}
            else if (Look = 7) then FX.NS_FX_Sparkles{Entity := E, Color := Tint}
            else if (Look = 8) then FX.NS_Trait_Haunted{Entity := E, Color := Tint}
            else FX.NS_Trait_Burning{Entity := E, Color := Tint}
        E.AddComponents(array{Fx})
        Sim.AddEntities(array{E})
        E.SetGlobalTransform(transform{Translation := At, Scale := vector3{Left := 6.0, Up := 6.0, Forward := 6.0}})
        option{show_orbs{Holder := E, Fx := Fx}}
    else false

StopOrbs(Orbs:?show_orbs)<suspends>:void =
    if (O := Orbs?):
        O.Fx.Stop()   # what is already out drifts off
        Sleep(4.0)
        O.Holder.RemoveFromParent()
