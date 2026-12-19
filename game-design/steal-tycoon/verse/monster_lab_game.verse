# Monster Lab engine v2: 8 labs on the Blender map, the slime belt, buy, earn, collect, steal, carry, drop, save,
# step-on lock pad (60 s, relock only from home), spawn at your own lab, non-lethal combat (knockback + stun +
# knock-out that drops carried jars) with 4 weapon tiers from item granters.
# Every jar is a pre-placed prop from a pool (ShelfJars: 6 per lab, BeltJars: one per belt button); Verse shows,
# hides, moves and recolours them. Rarity/mutation tables and RollJar live in jar_roll.verse (same module).
# shortcut: rebirth, events, shop items, leaderboard and real monster models come in later stages (DESIGN.md).
using { /Fortnite.com/Devices }
using { /Fortnite.com/Characters }
using { /Fortnite.com/Game }
using { /Fortnite.com/UI }
using { /Verse.org/Simulation }
using { /Verse.org/Colors }
using { /Verse.org/Assets }
using { /UnrealEngine.com/Temporary/SpatialMath }
using { /UnrealEngine.com/Temporary/UI }

MakeMsg<localizes>(S:string):message = "{S}"

ShelvesPerLab:int = 8

# Saved per player between sessions. Jars: one entry per shelf, -1 = empty, else (Species + 1) * 10000 + Rarity * 100 + Mutation.
lab_save := class<final><persistable>:
    Version:int = 1
    Cash:float = 100.0
    Rebirths:int = 0
    Jars:[]int = array{}
    Tier:int = 1

var Saves:weak_map(player, lab_save) = map{}

# 1234 -> "1.2K", 5600000 -> "5.6M"
Short(V:float):string =
    if (V >= 1000000000.0) then OneDecimal(V / 1000000000.0, "B")
    else if (V >= 1000000.0) then OneDecimal(V / 1000000.0, "M")
    else if (V >= 1000.0) then OneDecimal(V / 1000.0, "K")
    else if (I := Floor[V]) then "{I}"
    else "0"

OneDecimal(V:float, Suffix:string):string =
    if (W := Floor[V], T := Floor[V * 10.0]) then "{W}.{T - W * 10}{Suffix}" else "?{Suffix}"

RarityMaterial(R:int):material =
    case (R):
        0 => Materials.MI_Aura_Common{}
        1 => Materials.MI_Aura_Uncommon{}
        2 => Materials.MI_Aura_Rare{}
        3 => Materials.MI_Aura_Epic{}
        4 => Materials.MI_Aura_Legendary{}
        5 => Materials.MI_Aura_Mythic{}
        _ => Materials.MI_Aura_Secret{}

NoProp()<transacts>:?creative_prop = false

JarCost(J:jar_roll):float =
    if (R := Rarities[J.Rarity], M := Mutations[J.Mutation]) then R.Cost * M.Mult else 0.0

shelf_slot := class:
    var Roll:?jar_roll = false
    var Busy:logic = false          # its jar is being carried by a thief
    var Walking:logic = false       # walking home to its plinth: can't be stolen, earns nothing yet
    var WalkId:int = 0              # bumped to cancel a walk in progress

lab := class:
    Index:int
    var Owner:?player = false
    var Pending:float = 0.0         # money waiting on the collect pad
    var Slots:[]shelf_slot = array{}
    var Locked:logic = false
    var LockLeft:int = 0

belt_item := class:
    Index:int
    Bought:event() = event(){}
    var Roll:jar_roll = jar_roll{Rarity := 0, Mutation := 0}
    var Active:logic = false

carry := class:
    Roll:jar_roll
    FromLab:int
    FromShelf:int
    Stop:event() = event(){}

# Event handlers that need to remember which lab / shelf / belt slot / player they belong to.
shelf_handler := class:
    Game:monster_lab_game
    Lab:int
    Shelf:int
    OnPress(A:agent):void = Game.ShelfPressed(A, Lab, Shelf)

lab_handler := class:
    Game:monster_lab_game
    Lab:int
    OnHome(A:agent):void = Game.HomeEntered(A, Lab)
    OnCollect(A:agent):void = Game.CollectEntered(A, Lab)
    OnLock(A:agent):void = Game.LockPressed(A, Lab)

belt_handler := class:
    Game:monster_lab_game
    Index:int
    OnPress(A:agent):void = Game.BeltPressed(A, Index)

hit_handler := class:
    Game:monster_lab_game
    Who:agent
    OnDamaged(R:damage_result):void = Game.OnHit(Who, R)
    OnEliminated(R:elimination_result):void = Game.DropCarry(Who)

# One player's on-screen widgets (built in MakeHud, refreshed every second).
hud := class:
    Cash:text_block
    Rate:text_block
    Pad:text_block
    DoorBg:color_block
    Door:text_block
    Tier:text_block
    Reb:text_block
    Notice:text_block
    Rows:[]text_block
    RowBgs:[]color_block
    RowBoxes:[]widget

# Kid-friendly palette
Gold:color = MakeColorFromHex("FFC83D")
Silver:color = MakeColorFromHex("C9D6E3")
Bronze:color = MakeColorFromHex("E08A4F")
Grape:color = MakeColorFromHex("5B2A9E")
Lime:color = MakeColorFromHex("7CFF4F")
Sky:color = MakeColorFromHex("4FD8FF")
Hot:color = MakeColorFromHex("FF4F6E")
Mint:color = MakeColorFromHex("2ECC71")
Ink:color = MakeColorFromHex("1B1035")

Txt(C:color, Size:float):text_block = text_block{DefaultTextColor := C, DefaultTextSize := Size}

# Coloured rounded-looking chip: a colour block behind padded text.
Chip(Bg:color_block, T:widget, Pad:float):overlay =
    overlay:
        Slots := array:
            overlay_slot{Widget := Bg, HorizontalAlignment := horizontal_alignment.Fill, VerticalAlignment := vertical_alignment.Fill}
            overlay_slot{Widget := T, HorizontalAlignment := horizontal_alignment.Center, VerticalAlignment := vertical_alignment.Center, Padding := margin{Left := Pad, Right := Pad, Top := Pad * 0.5, Bottom := Pad * 0.5}}

RankColor(R:int):color =
    case (R):
        0 => Gold
        1 => Silver
        2 => Bronze
        _ => Grape

upgrade_handler := class:
    Game:monster_lab_game
    OnPress(A:agent):void = Game.UpgradePressed(A)

shop_handler := class:
    Game:monster_lab_game
    Tier:int
    OnPress(A:agent):void = Game.BuyTier(A, Tier)

monster_lab_game := class(creative_device):
    @editable ShelfButtons:[]button_device = array{}     # 8 labs x 8 plinths, lab-major
    @editable ShelfJars:[]creative_prop = array{}        # same order as ShelfButtons
    @editable Doors:[]barrier_device = array{}           # one per lab
    @editable LockPads:[]mutator_zone_device = array{}   # step on it to lock your door
    @editable LockButtons:[]button_device = array{}      # or press E at the lock panel (same lock)
    @editable ColorTags:[]billboard_device = array{}     # build_colortags.py: rarity-coloured tag pools, Common..Mythic
    @editable TagPoolSizes:[]int = array{50, 40, 30, 20, 14, 10}   # ColorTags per rarity, same order; others use the white tags
    @editable LockSigns:[]billboard_device = array{}     # over each door: OPEN / LOCKED 42s
    @editable HomeZones:[]mutator_zone_device = array{}  # covers the lab: deliver stolen jars here
    @editable CollectPads:[]mutator_zone_device = array{}
    @editable Spawners:[]player_spawner_device = array{}  # first 8 = in front of each lab (index = lab), rest = hub
    @editable Granters:[]item_granter_device = array{}    # weapon tier 1..4
    @editable TierButtons:[]button_device = array{}       # buy tier 2..4
    @editable MonsterCries:[]audio_player_device = array{}   # one cry per species, same order as MonsterNames (sfx/cries)
    @editable RareAlert:audio_player_device = audio_player_device{}   # heard by everyone when a hype monster spawns
    @editable UpgradeButtons:[]button_device = array{}   # one per lab, beside its spawn: buys the next weapon tier
    @editable UpgradeSigns:[]billboard_device = array{}   # sign over each upgrade station
    @editable TierPrices:[]float = array{100000.0, 10000000.0, 250000000.0}   # ~10 / 30 / 100 min of play (sim, no rebirth or steals)
    @editable BeltButtons:[]button_device = array{}
    @editable BeltJars:[]creative_prop = array{}          # now the glowing rarity ring under each monster
    @editable MonsterAssets:[]creative_prop_asset = array{}   # PB_Mon_<Name>, same order as MonsterNames
    @editable WalkAssets:[]creative_prop_asset = array{}      # PB_Mon_<Name>_Walk, same order
    @editable ShelfTags:[]billboard_device = array{}      # floating tag per plinth, same order as ShelfJars
    @editable BeltTags:[]billboard_device = array{}       # floating tag per belt slot
    @editable TagHeight:float = 230.0                     # cm above the feet, times the rarity scale
    @editable SlowSprint:class_and_team_selector_device = class_and_team_selector_device{}   # puts players in Class 1 (sprint 1.2x)
    @editable HitCooldown:float = 0.8                     # s: a player can only be knocked back/stunned once per this
    @editable CarrySlow:movement_modulator_device = movement_modulator_device{}
    @editable BeltLength:float = 13200.0                 # the belt runs from this device along +X
    @editable BeltSeconds:float = 30.0
    @editable SpawnEvery:float = 3.0
    @editable CarryHeight:float = 150.0
    @editable WalkSpeed:float = 250.0                    # cm/s, monsters walking home
    @editable LockSeconds:float = 60.0
    @editable MaxHealth:float = 300.0                    # big pool: a hit never eliminates
    @editable KnockAt:float = 60.0                       # health at or below this = knocked out
    @editable KnockOutSeconds:float = 2.5
    @editable TierPush:[]float = array{9.0, 14.0, 20.0, 28.0}   # horizontal knockback, m/s
    @editable TierStun:[]float = array{0.5, 0.8, 1.1, 1.4}      # seconds
    @editable PushLift:float = 6.0                              # upward m/s added to every knockback

    var Labs:[]lab = array{}
    var BeltItems:[]belt_item = array{}
    var ShelfHome:[]transform = array{}
    var LabOf:[player]int = map{}
    var Cash:[player]float = map{}
    var Rebirths:[player]int = map{}
    var Carrying:[agent]carry = map{}
    var Huds:[player]hud = map{}
    var Notices:[player]string = map{}
    var Tiers:[player]int = map{}
    var Stunned:[agent]logic = map{}
    var LastHit:[agent]float = map{}
    var ShelfMon:[]?creative_prop = array{}   # monster prop standing on each plinth
    var PoolUser:[]int = array{}   # per ColorTags entry: the tag key using it, -1 = free
    var KeyPool:[]int = array{}    # per tag key: its ColorTags index, -1 = its white tag
    var BeltMon:[]?creative_prop = array{}

    # ---------- monster props ----------
    # The old jar prop now shows SM_Aura: a rarity-coloured glow column around the monster, fading upward.
    RingAt(Pos:vector3, Rot:rotation, ?Sc:vector3 = vector3{X := 0.75, Y := 0.75, Z := 0.8})<transacts>:transform =
        transform{Translation := Pos - vector3{X := 0.0, Y := 0.0, Z := 34.0}, Rotation := Rot, Scale := Sc}
    # Aura size per roll: as wide as the monster; Legendary+ tall enough to wrap the whole body (moving aura, M_Aura).
    AuraScale(Roll:jar_roll)<transacts>:vector3 =
        Sz := if (R := Rarities[Roll.Rarity]) then R.Scale else 1.0
        H := if (Roll.Rarity >= 6) then 2.0 else if (Roll.Rarity = 5) then 1.8 else if (Roll.Rarity = 4) then 1.4 else 0.8
        vector3{X := 0.75 * Sz, Y := 0.75 * Sz, Z := H * Sz}
    FeetAt(Pos:vector3)<transacts>:vector3 = Pos - vector3{X := 0.0, Y := 0.0, Z := 35.0}
    # Models face +Y at yaw 0: labs on the -Y side face their door (+Y), the others turn around.
    ShelfRot(Idx:int)<transacts>:rotation =
        Yaw := if (Quotient[Idx, ShelvesPerLab] < 4) then 0.0 else 180.0
        MakeRotationFromYawPitchRollDegrees(Yaw, 0.0, 0.0)
    # Floating tag over a monster's head: name, income, and price on the belt.
    TagAt(Pos:vector3, Roll:jar_roll)<transacts>:vector3 =
        Sz := if (R := Rarities[Roll.Rarity]) then R.Scale else 1.0
        FeetAt(Pos) + vector3{X := 0.0, Y := 0.0, Z := TagHeight * Sz}
    # Tag keys: shelf index, then ShelfTags.Length + belt slot. A key shows its rarity's coloured tag when the pool has
    # one free, else its own white tag (ShelfTags/BeltTags). Secret has no pool: white.
    BeltKey(I:int)<transacts>:int = ShelfTags.Length + I
    WhiteTag(Key:int)<transacts>:?billboard_device =
        if (T := ShelfTags[Key]) then option{T}
        else if (T := BeltTags[Key - ShelfTags.Length]) then option{T}
        else false
    TagOf(Key:int)<transacts>:?billboard_device =
        if (I := KeyPool[Key], I >= 0, T := ColorTags[I]) then option{T} else WhiteTag(Key)
    ReleaseTag(Key:int):void =
        if (T := TagOf(Key)?) then T.HideText()
        if (I := KeyPool[Key], I >= 0, set PoolUser[I] = -1, set KeyPool[Key] = -1) {}
    TakeTag(Key:int, Rarity:int):?billboard_device =
        var Start:int = 0
        for (I := 0..Rarity - 1, N := TagPoolSizes[I]) do set Start += N
        End := if (N := TagPoolSizes[Rarity]) then Start + N else Start
        if (I := KeyPool[Key], I >= Start, I < End) then TagOf(Key)
        else:
            ReleaseTag(Key)
            var Got:int = -1
            for (I := Start..End - 1, Got < 0, U := PoolUser[I], U < 0) do set Got = I
            if (Got >= 0, set PoolUser[Got] = Key, set KeyPool[Key] = Got) {}
            TagOf(Key)
    TagText(Roll:jar_roll, Price:logic):string =
        Head := "{JarLabel(Roll)}\n+${Short(JarIncome(Roll))}/s"
        if (not Price?) then "{Head}\nWORTH ${Short(JarCost(Roll))}"
        else if (R := Rarities[Roll.Rarity], R.Buyable?) then "{Head}\nCOST ${Short(JarCost(Roll))}"
        else "{Head}\nSTEAL ONLY"
    ShowTag(Key:int, Roll:jar_roll, Pos:vector3, Price:logic):void =
        Lent := TakeTag(Key, Roll.Rarity)
        if (T := Lent?):
            T.SetText(MakeMsg(TagText(Roll, Price)))
            if (T.TeleportTo[TagAt(Pos, Roll), T.GetTransform().Rotation]) {}
            T.ShowText()
    # Each species' own cry, played where the monster is (buy, grab to steal, stolen home).
    Cry(Roll:jar_roll, Pos:vector3):void =
        if (D := MonsterCries[SpeciesOf(Roll)]):
            if (D.TeleportTo[Pos, IdentityRotation()]) {}
            D.Play()
    # Worth fighting over: Legendary+, an Epic with a big mutation (x4+), or any Prism (x10).
    IsHype(Roll:jar_roll)<transacts>:logic =
        Mult := if (M := Mutations[Roll.Mutation]) then M.Mult else 1.0
        if (Roll.Rarity >= 4 or (Roll.Rarity >= 3 and Mult >= 4.0) or Mult >= 10.0) then true else false
    AnnounceRare(Roll:jar_roll):void =
        RareAlert.Play()
        for (P : GetPlayspace().GetPlayers()) do Notify(P, "{JarLabel(Roll)} IS ON THE BELT! GRAB IT!")
    HideShelfTag(Idx:int):void =
        ReleaseTag(Idx)
    BeltRot()<transacts>:rotation = MakeRotationFromYawPitchRollDegrees(-90.0, 0.0, 0.0)

    SpawnMon(Roll:jar_roll, Pos:vector3, Rot:rotation)<transacts>:?creative_prop =
        if (Asset := MonsterAssets[SpeciesOf(Roll)]):
            Sz := if (R := Rarities[Roll.Rarity]) then R.Scale else 1.0
            Result := SpawnProp(Asset, transform{Translation := FeetAt(Pos), Rotation := Rot, Scale := vector3{X := Sz, Y := Sz, Z := Sz}})
            Result(0)
        else false   # MonsterAssets not wired

    # A creative_prop plays one anim, so walking = swap to the PB_Mon_<Name>_Walk prop at the same spot, and back.
    SwapShelfMon(Idx:int, Roll:jar_roll, Walk:logic):void =
        if (M := ShelfMon[Idx]?, Asset := (if (Walk?) then WalkAssets else MonsterAssets)[SpeciesOf(Roll)]):
            X := M.GetTransform()
            M.Dispose()
            Result := SpawnProp(Asset, X)
            if (set ShelfMon[Idx] = Result(0)) {}

    ClearShelfMon(Idx:int):void =
        if (M := ShelfMon[Idx]?) then M.Dispose()
        if (set ShelfMon[Idx] = false) {}

    ClearBeltMon(I:int):void =
        if (M := BeltMon[I]?) then M.Dispose()
        if (set BeltMon[I] = false) {}

    OnBegin<override>()<suspends>:void =
        set Labs = for (L := 0..Doors.Length - 1):
            lab{Index := L, Slots := for (S := 0..ShelvesPerLab - 1) do shelf_slot{}}
        set ShelfHome = for (J : ShelfJars) do J.GetTransform()
        set BeltItems = for (I := 0..BeltButtons.Length - 1) do belt_item{Index := I}
        for (J : ShelfJars) do J.Hide()
        for (T : ShelfTags) do T.HideText()
        for (T : ColorTags) do T.HideText()
        set PoolUser = for (T : ColorTags) do -1
        set KeyPool = for (K := 0..ShelfTags.Length + BeltTags.Length - 1) do -1
        set ShelfMon = for (J : ShelfJars) do NoProp()
        set BeltMon = for (J : BeltJars) do NoProp()
        for (D : Doors) do D.Disable()
        for (L -> Z : LockPads) do Z.AgentEntersEvent.Subscribe(lab_handler{Game := Self, Lab := L}.OnLock)
        for (L -> B : LockButtons):
            B.SetInteractionText(MakeMsg("Lock door"))
            B.InteractedWithEvent.Subscribe(lab_handler{Game := Self, Lab := L}.OnLock)
        Print("ML lock: {LockPads.Length} pads, {LockButtons.Length} buttons, {Doors.Length} doors")
        for (Sign : LockSigns) do Sign.SetText(MakeMsg("EMPTY LAB"))
        for (K -> B : TierButtons, Price := TierPrices[K]):
            B.SetInteractionText(MakeMsg("Buy weapon tier {K + 2}  ${Short(Price)}"))
            B.InteractedWithEvent.Subscribe(shop_handler{Game := Self, Tier := K + 2}.OnPress)
        for (B : UpgradeButtons):
            B.SetInteractionText(MakeMsg("Upgrade weapon"))
            B.InteractedWithEvent.Subscribe(upgrade_handler{Game := Self}.OnPress)
        for (Sign : UpgradeSigns) do Sign.SetText(MakeMsg("WEAPON UPGRADE"))
        for (L -> Z : HomeZones) do Z.AgentEntersEvent.Subscribe(lab_handler{Game := Self, Lab := L}.OnHome)
        for (L -> Z : CollectPads) do Z.AgentEntersEvent.Subscribe(lab_handler{Game := Self, Lab := L}.OnCollect)
        for (L := 0..Doors.Length - 1, S := 0..ShelvesPerLab - 1, B := ShelfButtons[L * ShelvesPerLab + S]):
            B.SetInteractionText(MakeMsg("Steal"))
            B.InteractedWithEvent.Subscribe(shelf_handler{Game := Self, Lab := L, Shelf := S}.OnPress)
        for (I -> B : BeltButtons):
            B.InteractedWithEvent.Subscribe(belt_handler{Game := Self, Index := I}.OnPress)
            Park(I)
        for (Sp : Spawners) do Sp.SpawnedEvent.Subscribe(OnSpawned)
        GetPlayspace().PlayerAddedEvent().Subscribe(OnPlayerAdded)
        GetPlayspace().PlayerRemovedEvent().Subscribe(OnPlayerRemoved)
        for (P : GetPlayspace().GetPlayers()) do OnPlayerAdded(P)
        spawn{ RunBelt() }
        spawn{ SaveLoop() }
        IncomeLoop()

    # ---------- players ----------
    OnPlayerAdded(P:player):void =
        var Free:int = -1
        for (L -> Lab : Labs, Free < 0, not Lab.Owner?) do set Free = L
        if (Lab := Labs[Free]):
            set Lab.Owner = option{P}
            set Lab.Pending = 0.0
            if (set LabOf[P] = Free) {}
            Save := if (S := Saves[P]) then S else lab_save{}
            if (set Cash[P] = Save.Cash) {}
            if (set Rebirths[P] = Save.Rebirths) {}
            if (set Tiers[P] = Save.Tier) {}
            if (Sign := LockSigns[Free]) then Sign.SetText(MakeMsg("OPEN"))
            for (S -> Code : Save.Jars, Code >= 0, Sp := Quotient[Code, 10000] - 1, Rest := Mod[Code, 10000], Rar := Quotient[Rest, 100], Mut := Mod[Rest, 100], Home := ShelfHome[Free * ShelvesPerLab + S]):
                PlaceJar(Free, S, jar_roll{Rarity := Rar, Mutation := Mut, Species := Sp}, Home.Translation, -1)
            MakeHud(P)
            HideBaseHud(P)
            RefreshUpgrade(P)
        else:
            Print("[MonsterLab] no free lab for a player")

    OnPlayerRemoved(P:player):void =
        DropCarry(P)
        if (L := LabOf[P], Lab := Labs[L]):
            set Lab.Owner = false
            set Lab.Pending = 0.0
            if (Sign := LockSigns[L]) then Sign.SetText(MakeMsg("EMPTY LAB"))
            if (Sign := UpgradeSigns[L]) then Sign.SetText(MakeMsg("WEAPON UPGRADE"))
            for (S -> Slot : Lab.Slots):
                set Slot.Roll = false
                set Slot.Walking = false
                set Slot.WalkId += 1
                if (Jar := ShelfJars[L * ShelvesPerLab + S], not Slot.Busy?):
                    Jar.Hide()
                    HideShelfTag(L * ShelvesPerLab + S)
                    ClearShelfMon(L * ShelvesPerLab + S)

    OnSpawned(A:agent):void =
        if (FC := A.GetFortCharacter[]):
            SlowSprint.ChangeClass(A)
            H := hit_handler{Game := Self, Who := A}
            FC.DamagedEvent().Subscribe(H.OnDamaged)
            FC.EliminatedEvent().Subscribe(H.OnEliminated)
            FC.SetMaxHealth(MaxHealth)
            FC.SetHealth(MaxHealth)
            if (P := player[A]):
                T := if (Have := Tiers[P]) then Have else 1
                if (G := Granters[T - 1]) then G.GrantItem(A)
                if (L := LabOf[P], Sp := Spawners[L]):     # always start at your own lab's door
                    X := Sp.GetTransform()
                    if (FC.TeleportTo[X.Translation + vector3{X := 0.0, Y := 0.0, Z := 30.0}, X.Rotation]) {}

    # ---------- combat ----------
    OnHit(Who:agent, R:damage_result):void =
        DropCarry(Who)
        if (FC := Who.GetFortCharacter[]):
            if (FC.GetHealth() <= KnockAt):
                FC.SetHealth(MaxHealth)
                if (P := player[Who]) then Notify(P, "KNOCKED OUT!")
                spawn{ Stun(Who, FC, KnockOutSeconds, 0.0) }
            else if (Now := GetSimulationElapsedTime(), Prev := (if (L := LastHit[Who]) then L else -100.0), Now - Prev >= HitCooldown, Inst := R.Instigator?, Hitter := Inst.GetInstigatorAgent[], Hitter <> Who, HFC := Hitter.GetFortCharacter[], set LastHit[Who] = Now):
                T := if (HP := player[Hitter], Have := Tiers[HP]) then Have else 1
                Push := if (V := TierPush[T - 1]) then V else 9.0
                Secs := if (V := TierStun[T - 1]) then V else 0.5
                D := FC.GetTransform().Translation - HFC.GetTransform().Translation
                Len := Sqrt(D.X * D.X + D.Y * D.Y)
                DX := if (Len > 1.0) then D.X / Len else 1.0
                DY := if (Len > 1.0) then D.Y / Len else 0.0
                FC.SetLinearVelocity(FromVector3(vector3{X := DX * Push, Y := DY * Push, Z := PushLift}))   # axis remap only
                spawn{ Stun(Who, FC, Secs, 0.3) }

    # Freezes in place after the knockback has had Delay seconds to carry them.
    Stun(Who:agent, FC:fort_character, Secs:float, Delay:float)<suspends>:void =
        if (Stunned[Who]) then return
        if (set Stunned[Who] = true) {}
        Sleep(Delay)
        FC.PutInStasis(stasis_args{AllowTurning := true, AllowFalling := true, AllowEmotes := false})
        Sleep(Secs)
        FC.ReleaseFromStasis()
        var Kept:[agent]logic = map{}
        for (K -> V : Stunned, K <> Who) do set Kept = ConcatenateMaps(Kept, map{K => V})
        set Stunned = Kept

    UpgradePressed(A:agent):void =
        if (P := player[A], Have := Tiers[P]):
            if (Have >= Granters.Length) then Notify(P, "Your weapon is maxed out!")
            else BuyTier(A, Have + 1)

    # The station at your lab shows your next tier and its price.
    RefreshUpgrade(P:player):void =
        if (L := LabOf[P], Have := Tiers[P]):
            Text := if (Price := TierPrices[Have - 1], Have < Granters.Length) then "UPGRADE WEAPON\nTier {Have + 1}  ${Short(Price)}" else "WEAPON MAXED"
            if (B := UpgradeButtons[L]) then B.SetInteractionText(MakeMsg(if (Have < Granters.Length) then "Upgrade weapon" else "Weapon maxed"))
            if (Sign := UpgradeSigns[L]) then Sign.SetText(MakeMsg(Text))

    BuyTier(A:agent, T:int):void =
        if (P := player[A], Have := Tiers[P], C := Cash[P], Price := TierPrices[T - 2]):
            if (Have >= T):
                Notify(P, "You already have tier {T}")
            else if (C < Price):
                Notify(P, "Need ${Short(Price)}")
            else if (G := Granters[T - 1]):
                if (set Cash[P] = C - Price, set Tiers[P] = T) {}
                G.GrantItem(A)
                Notify(P, "Weapon tier {T}!")
                RefreshUpgrade(P)
                SavePlayer(P)

    # ---------- belt ----------
    BeltStart():vector3 = GetTransform().Translation + vector3{X := 0.0, Y := 0.0, Z := 60.0}

    Park(I:int):void =
        if (Jar := BeltJars[I], B := BeltButtons[I], Item := BeltItems[I]):
            set Item.Active = false
            Jar.Hide()
            ReleaseTag(BeltKey(I))
            ClearBeltMon(I)
            B.Disable()
            Under := BeltStart() - vector3{X := 0.0, Y := 0.0, Z := 2000.0}
            if (Jar.TeleportTo[Under, IdentityRotation()]) {}
            if (B.TeleportTo[Under, IdentityRotation()]) {}

    RunBelt()<suspends>:void =
        loop:
            Sleep(SpawnEvery)
            var Free:int = -1
            for (I -> Item : BeltItems, Free < 0, not Item.Active?) do set Free = I
            if (Item := BeltItems[Free]) then spawn{ RideBelt(Item) }

    RideBelt(Item:belt_item)<suspends>:void =
        if (Jar := BeltJars[Item.Index], B := BeltButtons[Item.Index]):
            set Item.Roll = RollJar(1.0, 1.0)
            set Item.Active = true
            Start := BeltStart()
            End := Start + vector3{X := BeltLength, Y := 0.0, Z := 0.0}
            Low := vector3{X := 0.0, Y := 0.0, Z := 60.0}
            Jar.SetMaterial(RarityMaterial(Item.Roll.Rarity))
            if (Jar.TeleportTo[RingAt(Start, IdentityRotation(), ?Sc := AuraScale(Item.Roll))]) {}
            if (B.TeleportTo[Start - Low, IdentityRotation()]) {}
            Jar.Show()
            ClearBeltMon(Item.Index)
            NewMon := SpawnMon(Item.Roll, Start, BeltRot())
            if (set BeltMon[Item.Index] = NewMon) {}
            ShowTag(BeltKey(Item.Index), Item.Roll, Start, true)
            if (IsHype(Item.Roll)?) then AnnounceRare(Item.Roll)
            B.Enable()
            Buyable := if (R := Rarities[Item.Roll.Rarity], R.Buyable?) then true else false
            if (Buyable?):
                B.SetInteractionText(MakeMsg("Buy {JarLabel(Item.Roll)} ${Short(JarCost(Item.Roll))}"))
            else:
                B.SetInteractionText(MakeMsg("{JarLabel(Item.Roll)} (steal only)"))
            race:
                Item.Bought.Await()
                sync:
                    Jar.MoveTo(RingAt(End, IdentityRotation(), ?Sc := AuraScale(Item.Roll)), BeltSeconds)
                    B.MoveTo(End - Low, IdentityRotation(), BeltSeconds)
                    block:
                        if (M := BeltMon[Item.Index]?) then M.MoveTo(FeetAt(End), BeltRot(), BeltSeconds)
                    block:
                        if (T := TagOf(BeltKey(Item.Index))?) then T.MoveTo(TagAt(End, Item.Roll), T.GetTransform().Rotation, BeltSeconds)
            Park(Item.Index)

    BeltPressed(A:agent, I:int):void =
        if (P := player[A], Item := BeltItems[I], Item.Active?, L := LabOf[P], Lab := Labs[L]):
            Cost := JarCost(Item.Roll)
            if (not (R := Rarities[Item.Roll.Rarity], R.Buyable?)):
                Notify(P, "Secret monsters can't be bought, only stolen")
            else if (C := Cash[P], C < Cost):
                Notify(P, "Need ${Short(Cost)}")
            else if (S := FreeShelf[Lab], C := Cash[P], Jar := BeltJars[I]):
                if (set Cash[P] = C - Cost) {}
                From := MonPos(BeltMon, I, Jar)
                set Item.Active = false
                Item.Bought.Signal()
                PlaceJar(L, S, Item.Roll, From, -1)
                Cry(Item.Roll, From)
                Notify(P, "Bought {JarLabel(Item.Roll)}!")
                SavePlayer(P)
            else:
                Notify(P, "Your shelves are full")

    # ---------- shelves ----------
    FreeShelf(Lab:lab)<decides><transacts>:int =
        var Found:int = -1
        for (S -> Slot : Lab.Slots, Found < 0, not Slot.Roll?, not Slot.Busy?) do set Found = S
        Found >= 0
        Found

    # Positions below are "home coords": the plinth-top point the jar used; the monster's feet are 35 cm lower.
    MonPos(Mons:[]?creative_prop, Idx:int, Ring:creative_prop):vector3 =
        if (M := Mons[Idx]?) then M.GetTransform().Translation + vector3{X := 0.0, Y := 0.0, Z := 35.0}
        else Ring.GetTransform().Translation + vector3{X := 0.0, Y := 0.0, Z := 33.0}

    # Shows the shelf's monster with this roll. From = Home: appears at once (loading a save); else it walks home from From.
    # InLab: the lab whose inside From is in (-1 = outside every lab), so the walk leaves through that lab's door.
    PlaceJar(L:int, S:int, Roll:jar_roll, From:vector3, InLab:int):void =
        if (Lab := Labs[L], Slot := Lab.Slots[S], Jar := ShelfJars[L * ShelvesPerLab + S], Home := ShelfHome[L * ShelvesPerLab + S]):
            set Slot.Roll = option{Roll}
            set Slot.Busy = false
            Idx := L * ShelvesPerLab + S
            Jar.SetMaterial(RarityMaterial(Roll.Rarity))
            if (Jar.TeleportTo[RingAt(From, Home.Rotation, ?Sc := AuraScale(Roll))]) {}
            Jar.Show()
            ShowTag(Idx, Roll, From, false)
            ClearShelfMon(Idx)
            NewMon := SpawnMon(Roll, From, ShelfRot(Idx))
            if (set ShelfMon[Idx] = NewMon) {}
            if (DistanceXY(From, Home.Translation) > 5.0 or Abs(From.Z - Home.Translation.Z) > 5.0):
                StartWalk(L, S, From, InLab)

    # ---------- walking home ----------
    # Models face +Y at yaw 0, so facing direction D needs yaw = atan2(-D.X, D.Y).
    FaceTo(From:vector3, To:vector3)<transacts>:rotation =
        MakeRotationFromYawPitchRollDegrees(RadiansToDegrees(ArcTan(From.X - To.X, To.Y - From.Y)), 0.0, 0.0)

    # +1 if lab L's door is on the +Y side of its plinths, else -1.
    DoorSide(L:int):float =
        if (D := Doors[L], H := ShelfHome[L * ShelvesPerLab], D.GetTransform().Translation.Y < H.Translation.Y) then -1.0 else 1.0

    # Door waypoints in home coords on the floor (barrier origin = floor): Out = in front of the door, In = just inside.
    DoorPoint(L:int, Offset:float):vector3 =
        if (D := Doors[L]):
            P := D.GetTransform().Translation
            vector3{X := P.X, Y := P.Y + DoorSide(L) * Offset, Z := P.Z + 35.0}
        else vector3{}

    StartWalk(L:int, S:int, From:vector3, InLab:int):void =
        if (Lab := Labs[L], Slot := Lab.Slots[S], Home := ShelfHome[L * ShelvesPerLab + S]):
            set Slot.Walking = true
            set Slot.WalkId += 1
            FloorZ := DoorPoint(L, 0.0).Z
            H := Home.Translation
            Front := vector3{X := H.X, Y := H.Y + DoorSide(L) * 110.0, Z := FloorZ}
            var Rest:[]vector3 = array{}
            if (InLab >= 0, InLab <> L) then set Rest += array{DoorPoint(InLab, -150.0), DoorPoint(InLab, 300.0)}
            if (InLab <> L) then set Rest += array{DoorPoint(L, 300.0), DoorPoint(L, -150.0)}
            set Rest += array{vector3{X := DoorPoint(L, 0.0).X, Y := Front.Y, Z := FloorZ}, Front}   # centre aisle, then sideways: no plinth clipping
            # first: hop down to the floor a little way toward the next point (clears the belt edge)
            Next := if (R0 := Rest[0]) then R0 else Front
            Dir := vector3{X := Next.X - From.X, Y := Next.Y - From.Y, Z := 0.0}
            Len := Max(Dir.Length(), 1.0)
            Hop := Min(120.0, Len)
            Down := vector3{X := From.X + Dir.X / Len * Hop, Y := From.Y + Dir.Y / Len * Hop, Z := FloorZ}
            spawn{ WalkPath(L, S, Slot.WalkId, array{Down} + Rest, H) }

    WalkPath(L:int, S:int, Id:int, Path:[]vector3, Home:vector3)<suspends>:void =
        Idx := L * ShelvesPerLab + S
        for (N -> To : Path):
            if (N = 1, Lab := Labs[L], Slot := Lab.Slots[S], Slot.WalkId = Id, Roll := Slot.Roll?) then SwapShelfMon(Idx, Roll, true)   # landed: start the walk loop
            if (Lab := Labs[L], Slot := Lab.Slots[S], Slot.WalkId = Id, M := ShelfMon[Idx]?, Ring := ShelfJars[Idx]):
                Cur := M.GetTransform().Translation + vector3{X := 0.0, Y := 0.0, Z := 35.0}
                if (N = 0):   # drop / hop down to the floor, already facing the way it will walk
                    Fall := Abs(Cur.Z - To.Z)
                    StepTo(Idx, M, Ring, To, FaceTo(Cur, To), Clamp(Fall / 600.0, 0.25, 0.6))
                else if (DistanceXY(Cur, To) > 5.0):
                    Face := FaceTo(Cur, To)
                    M.MoveTo(M.GetTransform().Translation, Face, 0.2)   # turn first, then walk
                    StepTo(Idx, M, Ring, To, Face, DistanceXY(Cur, To) / WalkSpeed)
        # back to the idle loop, hop up onto the plinth and turn to face out
        if (Lab := Labs[L], Slot := Lab.Slots[S], Slot.WalkId = Id, Roll := Slot.Roll?) then SwapShelfMon(Idx, Roll, false)
        if (Lab := Labs[L], Slot := Lab.Slots[S], Slot.WalkId = Id, M := ShelfMon[Idx]?, Ring := ShelfJars[Idx]):
            Cur := M.GetTransform().Translation + vector3{X := 0.0, Y := 0.0, Z := 35.0}
            Peak := vector3{X := (Cur.X + Home.X) * 0.5, Y := (Cur.Y + Home.Y) * 0.5, Z := Max(Cur.Z, Home.Z) + 50.0}
            Face := FaceTo(Cur, Home)
            StepTo(Idx, M, Ring, Peak, Face, 0.2)
            StepTo(Idx, M, Ring, Home, ShelfRot(Idx), 0.2)
            if (Slot.WalkId = Id) then set Slot.Walking = false

    StepTo(Idx:int, M:creative_prop, Ring:creative_prop, To:vector3, Rot:rotation, Time:float)<suspends>:void =
        sync:
            M.MoveTo(FeetAt(To), Rot, Time)
            block:
                if (Lab := Labs[Quotient[Idx, ShelvesPerLab]], Slot := Lab.Slots[Mod[Idx, ShelvesPerLab]], Roll := Slot.Roll?):
                    Ring.MoveTo(RingAt(To, IdentityRotation(), ?Sc := AuraScale(Roll)), Time)
                else:
                    Ring.MoveTo(RingAt(To, IdentityRotation()), Time)
            block:
                if (T := TagOf(Idx)?, Lab := Labs[Quotient[Idx, ShelvesPerLab]], Slot := Lab.Slots[Mod[Idx, ShelvesPerLab]], Roll := Slot.Roll?):
                    T.MoveTo(TagAt(To, Roll), T.GetTransform().Rotation, Time)

    ShelfPressed(A:agent, L:int, S:int):void =
        if (P := player[A]):
            if (Own := LabOf[P], Own = L):
                Notify(P, "That's yours. Steal from other labs!")
            else if (Carrying[A]):
                Notify(P, "You're already carrying one")
            else if (Lab := Labs[L], Slot := Lab.Slots[S], Slot.Walking?):
                Notify(P, "It's still walking home!")
            else if (Lab := Labs[L], Slot := Lab.Slots[S], Roll := Slot.Roll?, not Slot.Busy?):
                StartCarry(A, L, S, Roll)

    # ---------- stealing ----------
    StartCarry(A:agent, L:int, S:int, Roll:jar_roll):void =
        if (Lab := Labs[L], Slot := Lab.Slots[S]):
            set Slot.Roll = false
            set Slot.Busy = true
            C := carry{Roll := Roll, FromLab := L, FromShelf := S}
            if (Ring := ShelfJars[L * ShelvesPerLab + S]) then Ring.Hide()
            HideShelfTag(L * ShelvesPerLab + S)
            if (set Carrying[A] = C) {}
            CarrySlow.Activate(A)
            if (P := player[A]) then Notify(P, "Run it home! Don't get hit")
            if (FC := A.GetFortCharacter[]) then Cry(Roll, FC.GetTransform().Translation)
            if (Owner := Lab.Owner?) then Notify(Owner, "Someone is stealing your {JarLabel(Roll)}!")
            spawn{ FollowCarrier(A, C) }

    # Facing for a carried monster: the way the thief faces.
    CarryRot(FC:fort_character)<transacts>:rotation =
        F := FC.GetTransform().Rotation.GetLocalForward()
        FaceTo(vector3{}, vector3{X := F.X, Y := F.Y, Z := 0.0})

    # Lift: straight up off the plinth, then an arc over the thief's head. Then it rides there, bobbing a little.
    FollowCarrier(A:agent, C:carry)<suspends>:void =
        Idx := C.FromLab * ShelvesPerLab + C.FromShelf
        if (M := ShelfMon[Idx]?, FC := A.GetFortCharacter[]):
            race:
                C.Stop.Await()
                block:
                    Start := M.GetTransform().Translation + vector3{X := 0.0, Y := 0.0, Z := 35.0}
                    M.MoveTo(FeetAt(Start + vector3{X := 0.0, Y := 0.0, Z := 70.0}), M.GetTransform().Rotation, 0.2)
                    Head := FC.GetTransform().Translation + vector3{X := 0.0, Y := 0.0, Z := CarryHeight}
                    Mid := vector3{X := (Start.X + Head.X) * 0.5, Y := (Start.Y + Head.Y) * 0.5, Z := Max(Start.Z + 70.0, Head.Z) + 40.0}
                    M.MoveTo(FeetAt(Mid), CarryRot(FC), 0.15)
                    M.MoveTo(FeetAt(FC.GetTransform().Translation + vector3{X := 0.0, Y := 0.0, Z := CarryHeight}), CarryRot(FC), 0.15)
                    ShowTag(Idx, C.Roll, FC.GetTransform().Translation + vector3{X := 0.0, Y := 0.0, Z := CarryHeight}, false)
                    var T:float = 0.0
                    loop:
                        if (Ch := A.GetFortCharacter[], Mon := ShelfMon[Idx]?):
                            set T += 0.1
                            Above := Ch.GetTransform().Translation + vector3{X := 0.0, Y := 0.0, Z := CarryHeight + 8.0 * Sin(T * 6.0)}
                            sync:
                                Mon.MoveTo(FeetAt(Above), CarryRot(Ch), 0.1)
                                block:
                                    if (Tag := TagOf(Idx)?) then Tag.MoveTo(TagAt(Above, C.Roll), Tag.GetTransform().Rotation, 0.1)
                        else:
                            Sleep(0.1)

    EndCarry(A:agent, C:carry):void =
        C.Stop.Signal()
        CarrySlow.Deactivate(A)
        var Kept:[agent]carry = map{}
        for (K -> V : Carrying, K <> A) do set Kept = ConcatenateMaps(Kept, map{K => V})
        set Carrying = Kept

    # The lab whose home zone holds this agent, or -1.
    LabAt(A:agent):int =
        var Found:int = -1
        for (K -> Z : HomeZones, Found < 0, Z.IsInVolume[A]) do set Found = K
        Found

    # Hit, eliminated or left while carrying: the monster drops to the floor and walks back to its plinth.
    DropCarry(A:agent):void =
        if (C := Carrying[A]):
            InLab := LabAt(A)
            EndCarry(A, C)
            if (Lab := Labs[C.FromLab], Slot := Lab.Slots[C.FromShelf], Jar := ShelfJars[C.FromLab * ShelvesPerLab + C.FromShelf]):
                set Slot.Busy = false
                Idx := C.FromLab * ShelvesPerLab + C.FromShelf
                if (Lab.Owner?):
                    set Slot.Roll = option{C.Roll}
                    From := MonPos(ShelfMon, Idx, Jar)
                    if (Jar.TeleportTo[RingAt(From, IdentityRotation(), ?Sc := AuraScale(C.Roll))]) {}
                    Jar.Show()
                    StartWalk(C.FromLab, C.FromShelf, From, InLab)
                else:
                    Jar.Hide()
                    HideShelfTag(Idx)
                    ClearShelfMon(Idx)
            if (P := player[A]) then Notify(P, "Dropped it!")

    HomeEntered(A:agent, L:int):void =
        if (P := player[A], Own := LabOf[P], Own = L, C := Carrying[A], Lab := Labs[L]):
            if (S := FreeShelf[Lab]):
                Idx := C.FromLab * ShelvesPerLab + C.FromShelf
                EndCarry(A, C)
                if (Victim := Labs[C.FromLab], Slot := Victim.Slots[C.FromShelf], J := ShelfJars[Idx], Home := ShelfHome[Idx]):
                    From := MonPos(ShelfMon, Idx, J)
                    set Slot.Busy = false
                    J.Hide()
                    HideShelfTag(Idx)
                    ClearShelfMon(Idx)
                    if (J.TeleportTo[RingAt(Home.Translation, Home.Rotation)]) {}
                    if (VP := Victim.Owner?) then SavePlayer(VP)
                    PlaceJar(L, S, C.Roll, From, L)
                    Cry(C.Roll, From)
                Notify(P, "Stolen: {JarLabel(C.Roll)}!")
                SavePlayer(P)
            else:
                Notify(P, "Your shelves are full")

    # ---------- money ----------
    LabRate(Lab:lab):float =
        var Total:float = 0.0
        for (Slot : Lab.Slots, J := Slot.Roll?, not Slot.Walking?) do set Total += JarIncome(J)
        Mult := if (P := Lab.Owner?, R := Rebirths[P]) then 1.0 + 0.5 * (R * 1.0) else 1.0
        Total * Mult

    IncomeLoop()<suspends>:void =
        loop:
            Sleep(1.0)
            for (Lab : Labs, Lab.Owner?) do set Lab.Pending += LabRate(Lab)
            Order := Ranked()
            for (Lab : Labs, P := Lab.Owner?) do UpdateHud(P, Lab, Order)

    CollectEntered(A:agent, L:int):void =
        if (P := player[A], Own := LabOf[P], Own = L, Lab := Labs[L], Lab.Pending > 0.0, C := Cash[P]):
            Got := Lab.Pending
            if (set Cash[P] = C + Got) {}
            set Lab.Pending = 0.0
            Notify(P, "+${Short(Got)}")
            SavePlayer(P)

    # ---------- lock ----------
    LockPressed(A:agent, L:int):void =
        Own := if (P := player[A], O := LabOf[P]) then O else -1
        Print("ML lock: lab {L} pressed by owner of lab {Own}")
        if (P := player[A], Own = L, Lab := Labs[L]):
            if (not Lab.Locked?) then spawn{ LockLab(L, P) }
            else Notify(P, "Already locked")
        else if (P := player[A]) then Notify(P, "That's not your lab")

    LockLab(L:int, P:player)<suspends>:void =
        if (Lab := Labs[L], Door := Doors[L]):
            set Lab.Locked = true
            Door.AddToIgnoreList(P)
            Door.Enable()
            Notify(P, "Door locked!")
            Secs := if (I := Floor[LockSeconds]) then I else 60
            for (Left := 0..Secs - 1):
                set Lab.LockLeft = Secs - Left
                if (Sign := LockSigns[L]) then Sign.SetText(MakeMsg("LOCKED {Secs - Left}s"))
                Sleep(1.0)
            set Lab.LockLeft = 0
            Door.Disable()
            Door.RemoveAllFromIgnoreList()
            set Lab.Locked = false
            if (Sign := LockSigns[L]) then Sign.SetText(MakeMsg(if (Lab.Owner?) then "OPEN" else "EMPTY LAB"))
            if (Lab.Owner?) then Notify(P, "Your door is OPEN! Step on the red lock plate at the back")

    # ---------- HUD and saving ----------
    # zaiyh: replace Fortnite's base HUD, keep only the sprint bar (not a listed element, so it stays) and the
    # interaction prompts (needed to steal and buy).
    HideBaseHud(P:player):void =
        GetPlayspace().GetHUDController().HideElementsForPlayer(P, array{
            creative_hud_identifier_health{}, creative_hud_identifier_health_numbers{},
            creative_hud_identifier_shields{}, creative_hud_identifier_shield_numbers{},
            creative_hud_identifier_minimap{}, creative_hud_identifier_elimination_counter{},
            creative_hud_identifier_experience_level{}, creative_hud_identifier_experience_supercharged{},
            creative_hud_identifier_experience_ui{}, creative_hud_identifier_player_count{},
            creative_hud_identifier_round_info{}, creative_hud_identifier_round_timer{},
            creative_hud_identifier_storm_notifications{}, creative_hud_identifier_storm_timer{},
            creative_hud_identifier_team_info{}, creative_hud_identifier_crafting_resources{},
            creative_hud_identifier_build_menu{}, creative_hud_identifier_pickup_stream{},
            creative_hud_identifier_hud_info{}, creative_hud_identifier_map_prompts{}})

    MakeHud(P:player):void =
        CashT := Txt(Lime, 54.0)
        RateT := Txt(Gold, 30.0)
        PadT := Txt(Sky, 30.0)
        DoorBg := color_block{DefaultColor := Mint, DefaultOpacity := 0.95}
        DoorT := Txt(NamedColors.White, 26.0)
        TierT := Txt(NamedColors.White, 26.0)
        RebT := Txt(NamedColors.White, 26.0)
        NoticeT := Txt(Gold, 44.0)
        Rows := for (I := 0..7) do Txt(Ink, 24.0)
        RowBgs := for (I := 0..7) do color_block{DefaultColor := RankColor(I), DefaultOpacity := 0.92}
        RowBoxes:[]widget = for (I := 0..7, T := Rows[I], Bg := RowBgs[I]) do Chip(Bg, T, 12.0)
        Money := stack_box:
            Orientation := orientation.Horizontal
            Slots := array:
                stack_box_slot{Widget := CashT, VerticalAlignment := vertical_alignment.Center, Padding := margin{Right := 36.0}}
                stack_box_slot{Widget := RateT, VerticalAlignment := vertical_alignment.Center, Padding := margin{Right := 36.0}}
                stack_box_slot{Widget := PadT, VerticalAlignment := vertical_alignment.Center}
        Bottom := Chip(color_block{DefaultColor := Ink, DefaultOpacity := 0.85}, Money, 28.0)
        Top := stack_box:
            Orientation := orientation.Horizontal
            Slots := array:
                stack_box_slot{Widget := Chip(DoorBg, DoorT, 20.0), Padding := margin{Right := 14.0}}
                stack_box_slot{Widget := Chip(color_block{DefaultColor := MakeColorFromHex("FF8A1F"), DefaultOpacity := 0.95}, TierT, 20.0), Padding := margin{Right := 14.0}}
                stack_box_slot{Widget := Chip(color_block{DefaultColor := MakeColorFromHex("B04FFF"), DefaultOpacity := 0.95}, RebT, 20.0)}
        BoardTitle := Txt(NamedColors.White, 30.0)
        BoardTitle.SetText(MakeMsg("TOP LABS"))
        Board := stack_box:
            Orientation := orientation.Vertical
            Slots := array:
                stack_box_slot{Widget := Chip(color_block{DefaultColor := Hot, DefaultOpacity := 0.95}, BoardTitle, 14.0), HorizontalAlignment := horizontal_alignment.Fill, Padding := margin{Bottom := 6.0}}
        for (Box : RowBoxes) do Board.AddWidget(stack_box_slot{Widget := Box, HorizontalAlignment := horizontal_alignment.Fill, Padding := margin{Bottom := 4.0}})
        Ui := canvas:
            Slots := array:
                canvas_slot{Widget := Top, Anchors := anchors{Minimum := vector2{X := 0.5, Y := 0.0}, Maximum := vector2{X := 0.5, Y := 0.0}}, Offsets := margin{Top := 24.0}, Alignment := vector2{X := 0.5, Y := 0.0}, SizeToContent := true}
                canvas_slot{Widget := NoticeT, Anchors := anchors{Minimum := vector2{X := 0.5, Y := 0.22}, Maximum := vector2{X := 0.5, Y := 0.22}}, Alignment := vector2{X := 0.5, Y := 0.5}, SizeToContent := true}
                canvas_slot{Widget := Bottom, Anchors := anchors{Minimum := vector2{X := 0.5, Y := 1.0}, Maximum := vector2{X := 0.5, Y := 1.0}}, Offsets := margin{Top := -150.0}, Alignment := vector2{X := 0.5, Y := 1.0}, SizeToContent := true}
                canvas_slot{Widget := Board, Anchors := anchors{Minimum := vector2{X := 1.0, Y := 0.2}, Maximum := vector2{X := 1.0, Y := 0.2}}, Offsets := margin{Left := -24.0}, Alignment := vector2{X := 1.0, Y := 0.0}, SizeToContent := true}
        if (PUI := GetPlayerUI[P]):
            PUI.AddWidget(Ui)
            if (set Huds[P] = hud{Cash := CashT, Rate := RateT, Pad := PadT, DoorBg := DoorBg, Door := DoorT, Tier := TierT, Reb := RebT, Notice := NoticeT, Rows := Rows, RowBgs := RowBgs, RowBoxes := RowBoxes}) {}

    UpdateHud(P:player, Lab:lab, Order:[]player):void =
        if (H := Huds[P], C := Cash[P]):
            H.Cash.SetText(MakeMsg("${Short(C)}"))
            H.Rate.SetText(MakeMsg("+${Short(LabRate(Lab))}/s"))
            H.Pad.SetText(MakeMsg("PAD ${Short(Lab.Pending)}"))
            if (Lab.Locked?):
                H.DoorBg.SetColor(Hot)
                H.Door.SetText(MakeMsg("DOOR LOCKED {Lab.LockLeft}s"))
            else:
                H.DoorBg.SetColor(Mint)
                H.Door.SetText(MakeMsg("DOOR OPEN"))
            Tr := if (W := Tiers[P]) then W else 1
            H.Tier.SetText(MakeMsg("WEAPON TIER {Tr}"))
            Rb := if (R := Rebirths[P]) then R else 0
            H.Reb.SetText(MakeMsg("REBIRTHS {Rb}"))
            for (I -> Row : H.Rows, Box := H.RowBoxes[I]):
                if (Q := Order[I], QL := LabOf[Q], QC := Cash[Q]):
                    Me := if (Q = P) then "   << YOU" else ""
                    Row.SetText(MakeMsg("#{I + 1}   LAB {QL + 1}   ${Short(QC)}{Me}"))
                    Box.SetVisibility(widget_visibility.Visible)
                else:
                    Box.SetVisibility(widget_visibility.Collapsed)

    # Players with a lab, richest first (n <= 8, so a simple pick-the-max loop).
    Ranked():[]player =
        var Left:[]player = for (P -> L : LabOf) do P
        var Out:[]player = array{}
        for (N := 1..Left.Length):
            var Best:int = -1
            var BestC:float = -1.0
            for (I -> P : Left, C := Cash[P], C > BestC):
                set Best = I
                set BestC = C
            if (B := Left[Best], Rest := Left.RemoveElement[Best]):
                set Out += array{B}
                set Left = Rest
        Out

    Notify(P:player, Text:string):void =
        if (set Notices[P] = Text) {}
        if (H := Huds[P]) then H.Notice.SetText(MakeMsg(Text))
        spawn{ ClearNotice(P, Text) }

    ClearNotice(P:player, Text:string)<suspends>:void =
        Sleep(3.0)
        if (Now := Notices[P], Now = Text, set Notices[P] = ""):
            if (H := Huds[P]) then H.Notice.SetText(MakeMsg(""))

    SavePlayer(P:player):void =
        if (P.IsActive[], L := LabOf[P], Lab := Labs[L], C := Cash[P], R := Rebirths[P]):
            Jars := for (Slot : Lab.Slots):
                if (J := Slot.Roll?) then (SpeciesOf(J) + 1) * 10000 + J.Rarity * 100 + J.Mutation else -1
            Tr := if (W := Tiers[P]) then W else 1
            if (set Saves[P] = lab_save{Cash := C, Rebirths := R, Jars := Jars, Tier := Tr}) {}

    SaveLoop()<suspends>:void =
        loop:
            Sleep(30.0)
            for (P -> L : LabOf) do SavePlayer(P)
