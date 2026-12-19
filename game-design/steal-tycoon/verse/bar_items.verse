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
# Tries the hotbar inventory first, then any Fortnite inventory on the character (AddItemDistribute).
GiveBarItems(P:player):[]monster_bar_item =
    var Got:[]monster_bar_item = array{}
    if (FC := P.GetFortCharacter[], E := FC.GetEntity[]):
        var Invs:[]fort_inventory_component = array{}
        for (I : E.FindDescendantComponents(fort_inventory_weapon_hotbar_component)) do set Invs += array{I}
        Hot := Invs.Length
        for (I : E.FindDescendantComponents(fort_inventory_component)) do set Invs += array{I}
        for (Inv : Invs, Got.Length = 0):
            Made:[]entity = array{Items.Item_BarShop{}, Items.Item_BarWeapon{}, Items.Item_BarSpeed{}, Items.Item_BarPasses{}, Items.Item_BarHome{}}
            for (Item : Made, Inv.AddItemDistribute(Item).GetSuccess[], C := Item.GetComponent[monster_bar_item]):
                set Got += array{C}
        Print("ML bar: hotbar inv {Hot}, all inv {Invs.Length - Hot}, items given {Got.Length}")
    else:
        Print("ML bar: no character entity yet")
    Got

# Still in an inventory (the hotbar empties when a player is eliminated).
StillHeld(Have:[]monster_bar_item)<decides><transacts>:void =
    C := Have[0]
    C.GetParentInventory[]
