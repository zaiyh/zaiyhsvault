# Where a character stands, in Scene Graph axes. Its own file because it needs both SpatialMath modules, and importing
# both makes vector3/transform ambiguous everywhere else.
using { /Fortnite.com/Characters }
using { /UnrealEngine.com/Temporary/SpatialMath }
using { /Verse.org/SpatialMath }

CharPlace(FC:fort_character)<transacts>:(/Verse.org/SpatialMath:)transform = FromTransform(FC.GetTransform())
