# Monster Lab: the V-Bucks Lab Store (VBUCKS-PLAN.md v2). Items + offers + the purchase router.
# Epic rules baked in: purchases apply only from GetEntitlementsChangedEvent; random items carry PaidRandomItem
# and show exact odds first; RestrictPaidRandomItems / RestrictDirectPromptsToPurchase are checked per player.
using { /UnrealEngine.com/Marketplace }
using { /Verse.org/Assets }
using { /Verse.org/Simulation }
using { /Fortnite.com/Devices }

# ---------- text (Epic: name <= 50, short <= 100, description <= 500; no "Buy now", no Item Shop words) ----------
StoreTxt<public> := module:
    Luck1<public><localizes>:message = "+1 Luck"
    Luck5<public><localizes>:message = "+5 Luck"
    Luck10<public><localizes>:message = "+10 Luck"
    Luck100<public><localizes>:message = "+100 Luck"
    LuckInfo<public><localizes>:message = "Raises your Luck Level in Monster Lab, which makes rarer monsters more likely. Odds for every rarity are shown in the Lab Store before you get it. Only works in Monster Lab."
    Spin<public><localizes>:message = "Lucky Wheel Spin"
    SpinInfo<public><localizes>:message = "One spin of the Lucky Wheel in Monster Lab. Odds: x2 money 5 min 30%, cash bag 16%, x2 money 10 min 20%, +5 Luck 15%, free rebirth 2%, free fusion 6%, free mutation 6% (each of the 12 mutations equally likely), x2 money 30 min 5%."
    Rebirth<public><localizes>:message = "Premium Rebirth"
    RebirthInfo<public><localizes>:message = "Rebirth in Monster Lab right away without the Luck it asks for. Your Luck resets like a normal rebirth."
    Level<public><localizes>:message = "Monster Level +1"
    LevelInfo<public><localizes>:message = "Raises the monster you picked in Monster Lab by 1 level."
    Vip<public><localizes>:message = "VIP Lab Pass"
    VipInfo<public><localizes>:message = "Monster Lab VIP: +100% cash from your lab, a VIP tag and +10 seconds of lab lock. Lasts forever, only in Monster Lab."
    WaveToxic<public><localizes>:message = "Toxic Wave"
    WaveFrost<public><localizes>:message = "Frostbite Wave"
    WaveVoid<public><localizes>:message = "Void Wave"
    WaveInfo<public><localizes>:message = "Starts a 5 minute mutation wave in Monster Lab for everyone in the server (or right after the running one). The exact chance is shown before you get it."
    Fuse<public><localizes>:message = "Fusion"
    FuseInfo<public><localizes>:message = "One use of the Fusion Machine in Monster Lab. Results: same tier 60%, next tier 30%, next tier + mutation 10% (each of the 12 mutations equally likely). Same tier's mutation: none 49.72%, Radiant 12.78%, Toxic 8.52%, Frozen 8.52%, Molten 5.68%, Shadow 4.26%, Candy 4.26%, Ghost 2.13%, Diamond 2.13%, Cosmic 1.14%, Glitch 0.57%, Prism 0.28%. Secret and up, title: none 60%, Destroyer 18%, Demon 12%, Angel 7%, Omnipotent 3%."
    Spiral<public><localizes>:message = "Spiral Lab"
    Blood<public><localizes>:message = "Blood Moon Lab"
    Dragon<public><localizes>:message = "Dragon Forge Lab"
    LabInfo<public><localizes>:message = "A new look for your lab in Monster Lab. Looks only, no bonus. Switch looks any time at your lab."

# ---------- items ----------
ml_item<public> := class<abstract><castable>(entitlement){}

# Consumables: applied then consumed (MaxCount high so several can be bought before they're used).
luck_1<public> := class<concrete>(ml_item):
    var Name<override>:message = StoreTxt.Luck1
    var ShortDescription<override>:message = StoreTxt.Luck1
    var Description<override>:message = StoreTxt.LuckInfo
    var Icon<override>:texture = StealTycoon.UI.Icons.T_Store_Luck1
    Consumable<override>:logic = true
    MaxCount<override>:int = 1000
    PaidRandomItem<override>:logic = true
    ConsequentialToGameplay<override>:logic = true
luck_5<public> := class<concrete>(ml_item):
    var Name<override>:message = StoreTxt.Luck5
    var ShortDescription<override>:message = StoreTxt.Luck5
    var Description<override>:message = StoreTxt.LuckInfo
    var Icon<override>:texture = StealTycoon.UI.Icons.T_Store_Luck5
    Consumable<override>:logic = true
    MaxCount<override>:int = 1000
    PaidRandomItem<override>:logic = true
    ConsequentialToGameplay<override>:logic = true
luck_10<public> := class<concrete>(ml_item):
    var Name<override>:message = StoreTxt.Luck10
    var ShortDescription<override>:message = StoreTxt.Luck10
    var Description<override>:message = StoreTxt.LuckInfo
    var Icon<override>:texture = StealTycoon.UI.Icons.T_Store_Luck10
    Consumable<override>:logic = true
    MaxCount<override>:int = 1000
    PaidRandomItem<override>:logic = true
    ConsequentialToGameplay<override>:logic = true
luck_100<public> := class<concrete>(ml_item):
    var Name<override>:message = StoreTxt.Luck100
    var ShortDescription<override>:message = StoreTxt.Luck100
    var Description<override>:message = StoreTxt.LuckInfo
    var Icon<override>:texture = StealTycoon.UI.Icons.T_Store_Luck100
    Consumable<override>:logic = true
    MaxCount<override>:int = 1000
    PaidRandomItem<override>:logic = true
    ConsequentialToGameplay<override>:logic = true
wheel_spin<public> := class<concrete>(ml_item):
    var Name<override>:message = StoreTxt.Spin
    var ShortDescription<override>:message = StoreTxt.Spin
    var Description<override>:message = StoreTxt.SpinInfo
    var Icon<override>:texture = StealTycoon.UI.Icons.T_Store_Spin
    Consumable<override>:logic = true
    MaxCount<override>:int = 1000
    PaidRandomItem<override>:logic = true
    ConsequentialToGameplay<override>:logic = true
premium_rebirth<public> := class<concrete>(ml_item):
    var Name<override>:message = StoreTxt.Rebirth
    var ShortDescription<override>:message = StoreTxt.Rebirth
    var Description<override>:message = StoreTxt.RebirthInfo
    var Icon<override>:texture = StealTycoon.UI.Icons.T_Store_Rebirth
    Consumable<override>:logic = true
    MaxCount<override>:int = 100
    ConsequentialToGameplay<override>:logic = true
level_up<public> := class<concrete>(ml_item):
    var Name<override>:message = StoreTxt.Level
    var ShortDescription<override>:message = StoreTxt.Level
    var Description<override>:message = StoreTxt.LevelInfo
    var Icon<override>:texture = StealTycoon.UI.Icons.T_Store_Level
    Consumable<override>:logic = true
    MaxCount<override>:int = 1000
    ConsequentialToGameplay<override>:logic = true
wave_toxic<public> := class<concrete>(ml_item):
    var Name<override>:message = StoreTxt.WaveToxic
    var ShortDescription<override>:message = StoreTxt.WaveToxic
    var Description<override>:message = StoreTxt.WaveInfo
    var Icon<override>:texture = StealTycoon.UI.Icons.T_Store_WaveToxic
    Consumable<override>:logic = true
    MaxCount<override>:int = 100
    PaidRandomItem<override>:logic = true
    ConsequentialToGameplay<override>:logic = true
wave_frost<public> := class<concrete>(ml_item):
    var Name<override>:message = StoreTxt.WaveFrost
    var ShortDescription<override>:message = StoreTxt.WaveFrost
    var Description<override>:message = StoreTxt.WaveInfo
    var Icon<override>:texture = StealTycoon.UI.Icons.T_Store_WaveFrost
    Consumable<override>:logic = true
    MaxCount<override>:int = 100
    PaidRandomItem<override>:logic = true
    ConsequentialToGameplay<override>:logic = true
wave_void<public> := class<concrete>(ml_item):
    var Name<override>:message = StoreTxt.WaveVoid
    var ShortDescription<override>:message = StoreTxt.WaveVoid
    var Description<override>:message = StoreTxt.WaveInfo
    var Icon<override>:texture = StealTycoon.UI.Icons.T_Store_WaveVoid
    Consumable<override>:logic = true
    MaxCount<override>:int = 100
    PaidRandomItem<override>:logic = true
    ConsequentialToGameplay<override>:logic = true
fuse_use<public> := class<concrete>(ml_item):
    var Name<override>:message = StoreTxt.Fuse
    var ShortDescription<override>:message = StoreTxt.Fuse
    var Description<override>:message = StoreTxt.FuseInfo
    var Icon<override>:texture = StealTycoon.UI.Icons.T_Store_Fuse
    Consumable<override>:logic = true
    MaxCount<override>:int = 100
    PaidRandomItem<override>:logic = true
    ConsequentialToGameplay<override>:logic = true

vip_pass<public> := class<concrete>(ml_item):
    var Name<override>:message = StoreTxt.Vip
    var ShortDescription<override>:message = StoreTxt.Vip
    var Description<override>:message = StoreTxt.VipInfo
    var Icon<override>:texture = StealTycoon.UI.Icons.T_Store_Vip
    ConsequentialToGameplay<override>:logic = true
spiral_lab<public> := class<concrete>(ml_item):
    var Name<override>:message = StoreTxt.Spiral
    var ShortDescription<override>:message = StoreTxt.Spiral
    var Description<override>:message = StoreTxt.LabInfo
    var Icon<override>:texture = StealTycoon.UI.Icons.T_Store_LabSpiral
blood_lab<public> := class<concrete>(ml_item):
    var Name<override>:message = StoreTxt.Blood
    var ShortDescription<override>:message = StoreTxt.Blood
    var Description<override>:message = StoreTxt.LabInfo
    var Icon<override>:texture = StealTycoon.UI.Icons.T_Store_LabBlood
dragon_lab<public> := class<concrete>(ml_item):
    var Name<override>:message = StoreTxt.Dragon
    var ShortDescription<override>:message = StoreTxt.Dragon
    var Description<override>:message = StoreTxt.LabInfo
    var Icon<override>:texture = StealTycoon.UI.Icons.T_Store_LabDragon

# ---------- offers (price in V-Bucks: 50..5000, multiples of 50) ----------
MakeOffer(Item:concrete_subtype(entitlement), Name:message, Info:message, Pic:texture, VBucks:float)<transacts>:entitlement_offer =
    entitlement_offer:
        EntitlementType := Item
        Price := MakePriceVBucks(VBucks)
        Name := Name
        Description := Info
        ShortDescription := Name
        Icon := Pic

# One row of the store: its offer, the screen text and whether it's a paid random item.
store_row := struct:
    Offer:entitlement_offer
    Icon:texture
    Title:string
    Info:string
    VBucks:int
    Random:logic

# ---------- the store: lives inside monster_lab_game (Game.Store), one per island ----------
lab_store := class:
    Game:monster_lab_game
    var Subs:[player]cancelable = map{}

    # Call from OnPlayerAdded: re-apply owned durables, apply any consumables bought while away, then listen.
    Join(P:player)<suspends>:void =
        ApplyOwned(P)
        S := GetEntitlementsChangedEvent(P, ml_item).Subscribe(OnChanged)
        if (set Subs[P] = S) {}

    Leave(P:player):void =
        if (S := Subs[P]) then S.Cancel()

    OnChanged(Info:tuple(player, []entitlement_change(ml_item))):void =
        spawn{ ApplyOwned(Info(0)) }

    # Owned counts are the truth: durables switch on, each unconsumed consumable is applied once then consumed.
    ApplyOwned(P:player)<suspends>:void =
        Ents := GetPurchasedEntitlements(P, ml_item)
        # Premium Rebirths first: a rebirth resets Luck, so Luck bought in the same batch must land after it.
        for (Owned : Ents, Owned(1) > 0, premium_rebirth[Owned(0)]) do ApplyConsumable(P, Owned(0), Owned(1))
        for (Owned : Ents, not premium_rebirth[Owned(0)]):
            Item := Owned(0)
            N := Owned(1)
            if (N > 0):
                if (vip_pass[Item]) then Game.SetVip(P)
                else if (spiral_lab[Item]) then Game.OwnTheme(P, 1)
                else if (blood_lab[Item]) then Game.OwnTheme(P, 2)
                else if (dragon_lab[Item]) then Game.OwnTheme(P, 3)
                else ApplyConsumable(P, Item, N)

    # Consume first, then apply: if consuming fails nothing is given; the next ApplyOwned retries.
    # (A suspending call can't sit in an if-condition, so each branch consumes in its body.)
    ApplyConsumable(P:player, Item:ml_item, N:int)<suspends>:void =
        if (luck_1[Item]):
            Ok := Take(P, luck_1, N)
            if (Ok?) then Game.GiveLuck(P, N * 1, "Lab Store")
        else if (luck_5[Item]):
            Ok := Take(P, luck_5, N)
            if (Ok?) then Game.GiveLuck(P, N * 5, "Lab Store")
        else if (luck_10[Item]):
            Ok := Take(P, luck_10, N)
            if (Ok?) then Game.GiveLuck(P, N * 10, "Lab Store")
        else if (luck_100[Item]):
            Ok := Take(P, luck_100, N)
            if (Ok?) then Game.GiveLuck(P, N * 100, "Lab Store")
        else if (wheel_spin[Item]):
            Ok := Take(P, wheel_spin, N)
            if (Ok?) then Game.AddPaidSpins(P, N)
        else if (premium_rebirth[Item]):
            Ok := Take(P, premium_rebirth, N)
            if (Ok?) then Game.AddPremiumRebirths(P, N)
        else if (level_up[Item]):
            Ok := Take(P, level_up, N)
            if (Ok?) then Game.AddPaidLevels(P, N)
        else if (wave_toxic[Item]):
            Ok := Take(P, wave_toxic, N)
            if (Ok?) then for (I := 1..N, M := Game.WaveChoices[0]) do Game.QueueWave(P, M)
        else if (wave_frost[Item]):
            Ok := Take(P, wave_frost, N)
            if (Ok?) then for (I := 1..N, M := Game.WaveChoices[1]) do Game.QueueWave(P, M)
        else if (wave_void[Item]):
            Ok := Take(P, wave_void, N)
            if (Ok?) then for (I := 1..N, M := Game.WaveChoices[2]) do Game.QueueWave(P, M)
        else if (fuse_use[Item]):
            Ok := Take(P, fuse_use, N)
            if (Ok?) then Game.AddFuseUses(P, N)

    Take(P:player, Type:concrete_subtype(ml_item), N:int)<suspends>:logic =
        ConsumeEntitlement(P, Type, ?Count := N)

    # The rows each tab shows (tab 0 Luck, 1 Labs, 2 Spins, 3 Passes, 4 Waves).
    Rows(Tab:int)<transacts>:[]store_row =
        if (Tab = 0) then array:
            store_row{Offer := MakeOffer(luck_1, StoreTxt.Luck1, StoreTxt.LuckInfo, StealTycoon.UI.Icons.T_Store_Luck1, 50.0), Icon := StealTycoon.UI.Icons.T_Store_Luck1, Title := "+1 LUCK", Info := "Luck level +1", VBucks := 50, Random := true}
            store_row{Offer := MakeOffer(luck_5, StoreTxt.Luck5, StoreTxt.LuckInfo, StealTycoon.UI.Icons.T_Store_Luck5, 200.0), Icon := StealTycoon.UI.Icons.T_Store_Luck5, Title := "+5 LUCK", Info := "Luck level +5", VBucks := 200, Random := true}
            store_row{Offer := MakeOffer(luck_10, StoreTxt.Luck10, StoreTxt.LuckInfo, StealTycoon.UI.Icons.T_Store_Luck10, 350.0), Icon := StealTycoon.UI.Icons.T_Store_Luck10, Title := "+10 LUCK", Info := "Luck level +10", VBucks := 350, Random := true}
            store_row{Offer := MakeOffer(luck_100, StoreTxt.Luck100, StoreTxt.LuckInfo, StealTycoon.UI.Icons.T_Store_Luck100, 2000.0), Icon := StealTycoon.UI.Icons.T_Store_Luck100, Title := "+100 LUCK", Info := "Luck level +100", VBucks := 2000, Random := true}
        else if (Tab = 1) then array:
            store_row{Offer := MakeOffer(spiral_lab, StoreTxt.Spiral, StoreTxt.LabInfo, StealTycoon.UI.Icons.T_Store_LabSpiral, 800.0), Icon := StealTycoon.UI.Icons.T_Store_LabSpiral, Title := "SPIRAL LAB", Info := "New look for your lab", VBucks := 800, Random := false}
            store_row{Offer := MakeOffer(blood_lab, StoreTxt.Blood, StoreTxt.LabInfo, StealTycoon.UI.Icons.T_Store_LabBlood, 800.0), Icon := StealTycoon.UI.Icons.T_Store_LabBlood, Title := "BLOOD MOON LAB", Info := "New look for your lab", VBucks := 800, Random := false}
            store_row{Offer := MakeOffer(dragon_lab, StoreTxt.Dragon, StoreTxt.LabInfo, StealTycoon.UI.Icons.T_Store_LabDragon, 800.0), Icon := StealTycoon.UI.Icons.T_Store_LabDragon, Title := "DRAGON FORGE LAB", Info := "New look for your lab", VBucks := 800, Random := false}
        else if (Tab = 2) then array:
            store_row{Offer := MakeOffer(wheel_spin, StoreTxt.Spin, StoreTxt.SpinInfo, StealTycoon.UI.Icons.T_Store_Spin, 100.0), Icon := StealTycoon.UI.Icons.T_Store_Spin, Title := "LUCKY WHEEL SPIN", Info := "One spin of the Lucky Wheel", VBucks := 100, Random := true}
        else if (Tab = 3) then array:
            store_row{Offer := MakeOffer(vip_pass, StoreTxt.Vip, StoreTxt.VipInfo, StealTycoon.UI.Icons.T_Store_Vip, 500.0), Icon := StealTycoon.UI.Icons.T_Store_Vip, Title := "VIP LAB PASS", Info := "+100% cash, VIP tag, +10 s lock", VBucks := 500, Random := false}
            store_row{Offer := MakeOffer(premium_rebirth, StoreTxt.Rebirth, StoreTxt.RebirthInfo, StealTycoon.UI.Icons.T_Store_Rebirth, 300.0), Icon := StealTycoon.UI.Icons.T_Store_Rebirth, Title := "REBIRTH NOW", Info := "Skip the Luck it asks for", VBucks := 300, Random := false}
            store_row{Offer := MakeOffer(level_up, StoreTxt.Level, StoreTxt.LevelInfo, StealTycoon.UI.Icons.T_Store_Level, 50.0), Icon := StealTycoon.UI.Icons.T_Store_Level, Title := "MONSTER LEVEL +1", Info := "Use it from a monster's card", VBucks := 50, Random := false}
            store_row{Offer := MakeOffer(fuse_use, StoreTxt.Fuse, StoreTxt.FuseInfo, StealTycoon.UI.Icons.T_Store_Fuse, 200.0), Icon := StealTycoon.UI.Icons.T_Store_Fuse, Title := "FUSION", Info := "One use of the Fusion Machine", VBucks := 200, Random := true}
        else array:
            store_row{Offer := MakeOffer(wave_toxic, StoreTxt.WaveToxic, StoreTxt.WaveInfo, StealTycoon.UI.Icons.T_Store_WaveToxic, 150.0), Icon := StealTycoon.UI.Icons.T_Store_WaveToxic, Title := "TOXIC WAVE", Info := "5 min, everyone in the server", VBucks := 150, Random := true}
            store_row{Offer := MakeOffer(wave_frost, StoreTxt.WaveFrost, StoreTxt.WaveInfo, StealTycoon.UI.Icons.T_Store_WaveFrost, 200.0), Icon := StealTycoon.UI.Icons.T_Store_WaveFrost, Title := "FROSTBITE WAVE", Info := "5 min, everyone in the server", VBucks := 200, Random := true}
            store_row{Offer := MakeOffer(wave_void, StoreTxt.WaveVoid, StoreTxt.WaveInfo, StealTycoon.UI.Icons.T_Store_WaveVoid, 400.0), Icon := StealTycoon.UI.Icons.T_Store_WaveVoid, Title := "VOID WAVE", Info := "5 min, everyone in the server", VBucks := 400, Random := true}

    # Opens Epic's own purchase window for one row. Random items are refused where the law or a parent says so.
    Buy(P:player, Row:store_row)<suspends>:string =
        if (Row.Random?, RestrictPaidRandomItems[P]):
            "Random items aren't available for your account or region"
        else:
            Bought := BuyOffer(P, Row.Offer)
            if (Bought?) then "Thanks! It's being added to your lab" else ""

    # For the game file (no Marketplace import there): random items blocked for this player?
    NoRandom(P:player)<transacts>:logic =
        if (RestrictPaidRandomItems[P]) then true else false

    # Players we may not show purchase nudges to (no V-Bucks pop-ups or "available!" signs for them).
    NoPrompts(P:player)<transacts>:logic =
        if (RestrictDirectPromptsToPurchase[P]) then true else false

# ---------- exact odds for the store screen (same maths as RollLucky in jar_roll.verse) ----------
# Chance of each rarity per jar at a luck level, in %, rounded to 2 decimals by the caller.
RarityOdds(Luck:int, Star:logic):[]float =
    W := RarityWeights(Luck, Star)
    var Total:float = 0.0
    for (X : W) do set Total += X
    for (X : W) do (if (Total > 0.0) then X * 100.0 / Total else 0.0)

# Rarity odds, now > after the extra luck: main belt, then Star Side.
LuckOddsText(NowLuck:int, AfterLuck:int):string =
    "MAIN BELT\n{OddsLines(NowLuck, AfterLuck, false)}STAR SIDE\n{OddsLines(NowLuck, AfterLuck, true)}"

OddsLines(NowLuck:int, AfterLuck:int, Star:logic):string =
    Now := RarityOdds(NowLuck, Star)
    After := RarityOdds(AfterLuck, Star)
    var Out:string = ""
    for (I -> R : Rarities, A := Now[I], B := After[I]) do set Out += "{R.Name} {Pct(A)} > {Pct(B)}\n"
    Out

Pct(V:float):string =
    if (V > 0.0, V < 0.1, H := Round[V * 10000.0]):   # tiny chances keep 4 decimals, so an exact odd never reads 0.00%
        Zeros := if (H < 10) then "000" else if (H < 100) then "00" else if (H < 1000) then "0" else ""
        "0.{Zeros}{H}%"
    else if (H := Round[V * 100.0]):
        W := Quotient[H, 100] or 0
        D := H - W * 100
        if (D < 10) then "{W}.0{D}%" else "{W}.{D}%"
    else "?%"
