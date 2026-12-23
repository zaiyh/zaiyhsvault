using { /Fortnite.com/Devices }
using { /UnrealEngine.com/Temporary/SpatialMath }
using { /Verse.org/Colors }
using { /Verse.org/Simulation }

# Item Shop (zaiyh 2026-12-22): its own stall, apart from the Lab Store and the Luck Lab. Five hands on the top row, four
# pieces of gear below. Screen: WBP_ItemShop. The buying itself is in monster_lab_game.verse (OpenItems).
# Row order is the screen's card order: 0-4 hands (also the hand ids in slap_glove.verse), 5 speed, 6 turret, 7 cloak, 8 trap.
item_row := struct<computes>:
    Name:string
    Price:float
    Push:float = 0.0    # hands: knockback, m/s
    Stun:float = 0.0    # hands: seconds
    PerUse:logic = false

ItemRows:[]item_row = array:
    item_row{Name := "SLIME HAND", Price := 0.0, Push := 9.0, Stun := 0.5}
    item_row{Name := "FROZEN HAND", Price := 100000.0, Push := 14.0, Stun := 0.9}
    item_row{Name := "VOID HAND", Price := 2500000.0, Push := 19.0, Stun := 1.2}
    item_row{Name := "DEMON HAND", Price := 50000000.0, Push := 24.0, Stun := 1.5}
    item_row{Name := "SPIRAL HAND", Price := 500000000.0, Push := 30.0, Stun := 2.0}
    item_row{Name := "SPEED BOOST", Price := 25000.0}
    item_row{Name := "STUN TURRET", Price := 250000.0}
    item_row{Name := "GHOST CLOAK", Price := 50000.0, PerUse := true}
    item_row{Name := "SLIME TRAP", Price := 25000.0, PerUse := true}

# Splash colour where that hand lands a slap.
HandTint(Id:int):color =
    if (Id = 1) then MakeColorFromSRGB(0.6, 0.95, 1.0)
    else if (Id = 2) then MakeColorFromSRGB(0.75, 0.3, 1.0)
    else if (Id = 3) then MakeColorFromSRGB(1.0, 0.35, 0.08)
    else if (Id = 4) then MakeColorFromSRGB(1.0, 0.85, 0.2)
    else MakeColorFromSRGB(0.9, 1.0, 0.15)

# A bought trap lying on the map.
placed_trap := class<unique>:
    Prop:creative_prop
    Owner:player
    At:vector3

# Every floor on the map a trap can lie on: the grass, the shop paving and crosswalks, a lab's ground floor, a lab's upper floor (cm).
TrapFloors:[]float = array{1152.0, 1157.0, 1182.0, 1582.0}

# Height for a trap under a player standing at height Z (the middle of the body, about 94 cm up): the nearest known floor, or
# just the player's feet when they stand on something else (stairs, the belt).
TrapHeight(Z:float)<transacts>:float =
    Feet := Z - 94.0
    var Best:float = Feet
    var Gap:float = 16.0
    for (F : TrapFloors, Abs(F - Feet) < Gap):
        set Best = F
        set Gap = Abs(F - Feet)
    Best
