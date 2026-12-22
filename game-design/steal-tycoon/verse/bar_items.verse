# Bottom item bar (option 1: Scene Graph custom items, Beta). Items/Item_Bar<Name> prefabs carry the HypeHUD icons
# (MonsterHotbarIcons) and a monster_bar_item whose Slot says what using them does (monster_lab_game.UseBarItem).
using { /Verse.org/SceneGraph }
using { /Verse.org/Simulation }
using { /UnrealEngine.com/Itemization }
using { /Fortnite.com/Itemization }
using { /Fortnite.com/Characters }

monster_bar_item := class(item_component):
    @editable Slot:int = 0   # 0 SHOP, 1 WEAPON, 2 SPEED, 3 PASSES, 4 HOME

# Puts one of each bar item in P's hotbar and returns their monster_bar_item parts.
# The player's inventory (Epic: the "Inventory Root") hangs off the player entity itself, not the character.
# AddItemDistribute on the root put the items in a hidden subinventory (log said "items given 5", bar empty), so
# each item goes straight into the weapon hotbar (fort_inventory_weapon_hotbar_component), the one the BR HUD draws.
GiveBarItems(P:player):[]monster_bar_item =
    var Got:[]monster_bar_item = array{}
    var Roots:[]inventory_component = array{}
    for (Child : P.GetEntities(), Inv := Child.GetComponent[inventory_component]) do set Roots += array{Inv}
    if (Own := P.GetComponent[inventory_component]) then set Roots += array{Own}
    var Bars:[]fort_inventory_weapon_hotbar_component = array{}
    for (R : Roots, Sub : R.FindInventories()):
        Slots := if (F := fort_inventory_component[Sub], N := F.GetMaxSlots[]) then N else -1
        IsBar := if (fort_inventory_weapon_hotbar_component[Sub]) then "HOTBAR" else ""
        Print("ML bar: sub slots {Slots} items {Sub.GetItems().Length} {IsBar}")
        if (H := fort_inventory_weapon_hotbar_component[Sub]) then set Bars += array{H}
    for (H : Bars, Got.Length = 0):
        H.SetMaxSlots(6)   # pickaxe + our 5
        Made:[]entity = array{Items.Item_BarShop{}, Items.Item_BarWeapon{}, Items.Item_BarSpeed{}, Items.Item_BarPasses{}, Items.Item_BarHome{}}
        for (Item : Made, H.AddItem(Item).GetSuccess[], C := Item.GetComponent[monster_bar_item]):
            set Got += array{C}
    if (Got.Length = 0):
        for (Root : Roots, Got.Length = 0):
            Made:[]entity = array{Items.Item_BarShop{}, Items.Item_BarWeapon{}, Items.Item_BarSpeed{}, Items.Item_BarPasses{}, Items.Item_BarHome{}}
            for (Item : Made, Root.AddItemDistribute(Item).GetSuccess[], C := Item.GetComponent[monster_bar_item]):
                set Got += array{C}
    Print("ML bar: roots {Roots.Length}, hotbars {Bars.Length}, items given {Got.Length}")
    Got

# Still in an inventory (the hotbar empties when a player is eliminated).
StillHeld(Have:[]monster_bar_item)<decides><transacts>:void =
    C := Have[0]
    C.GetParentInventory[]

# Puts away anything P is holding and returns it, for the Ghost Cloak: fort_character.Hide() leaves held items floating in the air (Epic forum bug 2720161).
PutAway(P:player):[]item_component =
    var Put:[]item_component = array{}
    for (Child : P.GetEntities(), Root := Child.GetComponent[inventory_component], Sub : Root.FindInventories()):
        Holding := Sub.GetEquippedItems()
        for (Held : Holding, Item := Held.GetComponent[item_component], Item.Unequip().GetSuccess[]) do set Put += array{Item}
    Put
