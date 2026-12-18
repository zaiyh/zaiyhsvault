# Player teleport through the long-standing /UnrealEngine.com overload (zaiyh 2026-12-18: nobody ever left the lobby; the
# /Verse.org TeleportTo, new in FN 44.00, reported success without moving the player). Its own file: importing this
# SpatialMath next to /Verse.org/SpatialMath in the main device makes vector3 and rotation ambiguous.
using { /Fortnite.com/Characters }
using { /UnrealEngine.com/Temporary/SpatialMath }

# Forward/Left/Up are /Verse.org axes (Left = -Y). Yaw turns the same way in both systems (clockwise seen from above).
BTTeleport<public>(C:fort_character, Forward:float, Left:float, Up:float, YawDeg:float)<transacts><decides>:void =
    C.TeleportTo[vector3{X := Forward, Y := -Left, Z := Up}, MakeRotationFromYawPitchRollDegrees(YawDeg, 0.0, 0.0)]
