# Stun turret (zaiyh 2026-12-22, like the one at 2:09 of his Steal a Brainrot video): the model and its lightning.
# Rules, aiming and price: "stun turret" section of monster_lab_game.verse. Meshes: blender/stun_turret.py, uefn/build_stun_turret.py.
# Entities, not creative props, so turrets never use up the 100-prop limit.
using { /Verse.org/SceneGraph }
using { /Verse.org/Simulation }
using { /Verse.org/SpatialMath }

stun_turret := class:
    Base:entity   # solid, stays still
    Head:entity   # turns on the same spot

    Aim(At:transform):void = Head.SetGlobalTransform(At)
    Remove():void =
        Base.RemoveFromParent()
        Head.RemoveFromParent()

MakeTurret(P:player, At:transform):?stun_turret =
    if (Sim := P.GetSimulationEntity[]):
        B := entity{}
        B.AddComponents(array{Props.SM_TurretBase{Entity := B}})
        H := entity{}
        H.AddComponents(array{Props.SM_TurretHead{Entity := H, Collidable := false, Queryable := false}})   # else turning shoves people
        Sim.AddEntities(array{B, H})
        B.SetGlobalTransform(At)
        H.SetGlobalTransform(At)
        option{stun_turret{Base := B, Head := H}}
    else:
        false

# A lightning bolt that jumps through Frames, one every 0.06 s.
ZapBolt(P:player, Frames:[]transform)<suspends>:void =
    if (Sim := P.GetSimulationEntity[]):
        E := entity{}
        E.AddComponents(array{Props.SM_ZapBolt{Entity := E, Collidable := false, Queryable := false}})
        Sim.AddEntities(array{E})
        for (T : Frames):
            E.SetGlobalTransform(T)
            Sleep(0.06)
        E.RemoveFromParent()
