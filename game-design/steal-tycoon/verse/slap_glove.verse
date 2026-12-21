# Floating slap glove (zaiyh 2026-12-21, like the glove at 1:24 of his Steal a Brainrot video): it rides in the air at
# the player's right side, never on the hand. Slap() swings the fingers forward and back in SwingTime seconds.
using { /Verse.org/SceneGraph }
using { /Verse.org/Simulation }
using { /Verse.org/SpatialMath }
using { /Verse.org/Colors }
using { /Fortnite.com/Characters }

SwingTime:float = 0.27    # measured on the video
SwingDegrees:float = 100.0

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
            Swing := if (SlapAge < SwingTime) then SwingDegrees * Sin(PiFloat * SlapAge / SwingTime) else 0.0
            Paw.SetLocalTransform(transform{
                Translation := vector3{Left := -75.0, Up := -5.0 + 5.0 * Sin(Age * 2.5), Forward := 10.0},
                Rotation := MakeRotationFromEulerDegrees(0.0, Swing - 90.0, 0.0),   # rest: fingers point right
                Scale := vector3{Left := 1.0, Up := 1.0, Forward := 1.0}})
            Sleep(0.0)
        Anchor.RemoveFromParent()

MakeSlapGlove(FC:fort_character):slap_glove =
    Hand := entity{}
    M := Props.SM_SlapPaw{Entity := Hand, Collidable := false, Queryable := false}   # else it shoves its own player
    Hand.AddComponents(array{M})
    Root := entity{}
    Root.AddEntities(array{Hand})
    slap_glove{Char := FC, Anchor := Root, Paw := Hand, Mesh := M}

# Green goo burst where a slap lands.
SlapSplat(P:player, At:vector3)<suspends>:void =
    if (Sim := P.GetSimulationEntity[]):
        E := entity{}
        E.AddComponents(array{FX.NS_FX_Burst{Entity := E, Color := MakeColorFromSRGB(0.45, 1.0, 0.1)}})
        Sim.AddEntities(array{E})
        E.SetGlobalTransform(transform{Translation := At})
        Sleep(2.0)
        E.RemoveFromParent()
