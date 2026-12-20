# TEST ONLY (zaiyh 2026-12-20): can each player see different monsters? (Scene Graph SetPresentableToPlayers, Beta)
# Place one per_player_test device near the belt. Each player who joins gets their own Brainstalker in a row
# in front of the device, shown ONLY to them. One extra Brainstalker at the start of the row is shown to everyone.
# Pass = with 2 players, each sees the shared one + only their own. Must also pass on a private PUBLISHED version
# (Epic bug FORT-1041968: hidden in editor sessions, visible to all once published).
using { /Fortnite.com/Devices }
using { /Verse.org/Simulation }
using { /Verse.org/SceneGraph }
using { /Verse.org/SpatialMath }
using { /UnrealEngine.com/Temporary/SpatialMath }

per_player_test := class(creative_device):
    var NextOffset:float = 0.0

    OnBegin<override>()<suspends>:void =
        Make(false)   # shared control: everyone sees it
        for (P : GetPlayspace().GetPlayers()) do AddFor(P)
        GetPlayspace().PlayerAddedEvent().Subscribe(AddFor)

    AddFor(P:player):void = Make(option{array{P}})

    Make(Who:?[]player):void =
        if (Root := GetSimulationEntity[]):
            T := FromTransform(GetTransform())
            E := entity{}
            E.AddComponents(array{transform_component{Entity := E}, Brainstalker_Meshy.SK_BrainstalkerWalk{Entity := E}})
            Root.AddEntities(array{E})
            E.SetGlobalTransform((/Verse.org/SpatialMath:)transform{Translation := T.Translation + (/Verse.org/SpatialMath:)vector3{Left := NextOffset, Up := 0.0, Forward := 0.0}, Rotation := T.Rotation, Scale := T.Scale})
            E.SetPresentableToPlayers(Who)
            set NextOffset += 300.0
