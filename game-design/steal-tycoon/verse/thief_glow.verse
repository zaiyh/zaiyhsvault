# Red light + red beam on a thief who is carrying a monster (LOOK-PLAN 7), so everyone can see who to chase.
# Rides on the character the same way slap_glove.verse does. Beam mesh and material: uefn/build_thief_beam.py.
using { /Verse.org/SceneGraph }
using { /Verse.org/Simulation }
using { /Verse.org/SpatialMath }
using { /Verse.org/Colors }
using { /Fortnite.com/Characters }

# BeamUp = cm above the character's centre where the beam starts (over the carried monster's name tag).
ThiefGlow(FC:fort_character, BeamUp:float, Stop:event())<suspends>:void =
    if (Body := FC.GetEntity[]):
        Beam := entity{}
        Beam.AddComponents(array{Props.SM_ThiefBeam{Entity := Beam, Collidable := false, Queryable := false}})
        Lamp := entity{}
        Lamp.AddComponents(array{sphere_light_component{Entity := Lamp, Intensity := 60.0, AttenuationRadius := option{700.0},
            SourceRadius := 0.0, CastShadows := false, ColorFilter := MakeColorFromSRGB(1.0, 0.0, 0.0)}})
        Root := entity{}
        Root.AddEntities(array{Beam, Lamp})
        Body.AddEntities(array{Root})
        Root.SetGlobalTransform(CharPlace(FC))
        Beam.SetLocalTransform(transform{Translation := vector3{Left := 0.0, Up := BeamUp, Forward := 0.0}, Scale := vector3{Left := 1.0, Up := 6.0, Forward := 1.0}})
        Lamp.SetLocalTransform(transform{Translation := vector3{Left := 0.0, Up := 40.0, Forward := -60.0}})
        race:
            Stop.Await()
            loop:                       # eliminated or left: the character goes before the carry ends
                if (not FC.IsActive[]) then break
                Sleep(0.25)
        Root.RemoveFromParent()
