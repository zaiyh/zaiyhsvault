# Where a player looks, and moving devices, in (Forward, Left, Up). Apart from the game file because it needs the old SpatialMath types.
using { /Fortnite.com/Characters }
using { /Fortnite.com/Devices }
using { /UnrealEngine.com/Temporary/SpatialMath }

ViewDirection<internal>(C:fort_character)<transacts>:tuple(float, float, float) =
    F := C.GetViewRotation().GetLocalForward()
    (F.X, -F.Y, F.Z)

MoveDevice<internal>(D:creative_object, Forward:float, Left:float, Up:float):void =
    if (D.TeleportTo[vector3{X := Forward, Y := -Left, Z := Up}, IdentityRotation()]) {}
