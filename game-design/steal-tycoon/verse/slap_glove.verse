# Floating slap glove (zaiyh 2026-12-21, like the glove at 1:24 of his Steal a Brainrot video): it rides in the air at
# the player's right side, never on the hand. Slap() winds up, shoots out in front, sweeps across and springs back.
using { /Verse.org/SceneGraph }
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

slap_glove := class:
    Char:fort_character
    Anchor:entity   # sits on the character
    Paw:entity      # child of Anchor, held out to the right
    Mesh:mesh_component
    var SlapAge:float = 10.0

    Show(On:logic):void = if (On?) then Mesh.Enable() else Mesh.Disable()
    Slap():void = set SlapAge = 0.0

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
        var Prev:float = GetSimulationElapsedTime()
        var Age:float = 0.0
        var Apart:float = 0.0
        var Told:logic = false
        loop:
            if (not Char.IsActive[]) then break
            Now := GetSimulationElapsedTime()
            Dt := Now - Prev
            set Prev = Now
            set Age += Dt
            set SlapAge += Dt
            Want := CharPlace(Char)
            if (Loose?):
                Anchor.SetGlobalTransform(Want)
            else:
                Gap := Distance(Probe * Anchor.GetGlobalTransform(), Probe * Want)
                set Apart = if (Gap > 100.0) then Apart + Dt else 0.0
                if (Apart > 0.5, Sim := P.GetSimulationEntity[]):
                    Print("ML slap: glove did not follow the character (gap {Gap} cm), moving it by hand")
                    set Loose = true
                    Sim.AddEntities(array{Anchor})
                else if (Age > 10.0, not Told?):
                    set Told = true
                    Print("ML slap: glove attached, gap {Gap} cm")
            K := SlapPose(SlapAge)
            if (Right := K[0], Up := K[1], Fwd := K[2], Turn := K[3], Tilt := K[4], Twist := K[5], Size := K[6], Stretch := K[7]):
                Paw.SetLocalTransform(transform{
                    Translation := vector3{Left := -Right, Up := Up + 6.0 * Sin(Age * 2.5), Forward := Fwd},
                    # wrist first, then the turn; the sines are a loose idle sway
                    Rotation := MakeRotationFromEulerDegrees(Tilt + 5.0 * Sin(Age * 1.7), 0.0, Twist + 7.0 * Sin(Age * 2.1 + 1.0)) *
                        MakeRotationFromEulerDegrees(0.0, Turn - 90.0 + 6.0 * Sin(Age * 1.3), 0.0),
                    Scale := vector3{Left := Size, Up := Size, Forward := Size * Stretch}})
            Sleep(0.0)
        Anchor.RemoveFromParent()

MakeSlapGlove(FC:fort_character):slap_glove =
    Hand := entity{}
    M := Props.SM_SlapPaw{Entity := Hand, Collidable := false, Queryable := false}   # else it shoves its own player
    Hand.AddComponents(array{M})
    Root := entity{}
    Root.AddEntities(array{Hand})
    slap_glove{Char := FC, Anchor := Root, Paw := Hand, Mesh := M}

# Goo burst where a slap lands: yellow-lime, because plain green vanished against the grass. The stun turret uses it in blue.
SlapSplat(P:player, At:vector3, ?Tint:color = MakeColorFromSRGB(0.9, 1.0, 0.15))<suspends>:void =
    if (Sim := P.GetSimulationEntity[]):
        E := entity{}
        E.AddComponents(array{FX.NS_FX_Burst{Entity := E, Color := Tint}})
        Sim.AddEntities(array{E})
        E.SetGlobalTransform(transform{Translation := At})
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
