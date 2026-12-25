# Monster Lab engine v2: 8 labs on the Blender map, the slime belt, buy, earn, collect, steal, carry, drop, save,
# step-on lock pad (60 s, relock only from home), spawn at your own lab, non-lethal combat (knockback + stun +
# knock-out that drops carried jars). Saving: lab_save + SavePlayer. Every number a designer may tune is an @editable.
# Every aura disc is a pre-placed prop from a pool (ShelfJars: 8 per lab, BeltJars: one per belt button); Verse shows,
# hides, moves and recolours them. Rarity/mutation tables and RollJar live in jar_roll.verse (same module).
using { /Fortnite.com/Devices }
using { /Fortnite.com/Devices/CreativeAnimation }
using { /Fortnite.com/Characters }
using { /Fortnite.com/Game }
using { /Fortnite.com/UI }
using { /Verse.org/Simulation }
using { /Verse.org/Random }
using { /Verse.org/Colors }
using { /Verse.org/Assets }
using { /Verse.org/Input }
using { /UnrealEngine.com/Itemization }
using { /UnrealEngine.com/Social }      # who is in a player's party (friends)
using { /Verse.org/AgentGroup }
using { /Fortnite.com/Input/Character }
using { /UnrealEngine.com/Temporary/SpatialMath }
using { /UnrealEngine.com/Temporary/UI }
using { HypeHUD.MonsterLabHUD }   # WBP_MonsterLabHUD, exported by HypeHUD
using { HypeHUD.MonsterShop }     # WBP_MonsterShop (shop demo), exported by HypeHUD
using { HypeHUD.ItemShop }        # WBP_ItemShop: hands, speed, turret, cloak, traps (9 cards)
using { HypeHUD.LuckShop }        # WBP_LuckShop: UPGRADE LUCK screen (4 rows, click or D-pad)
using { HypeHUD.Rebirth }         # WBP_Rebirth: rebirth stand screen
using { HypeHUD.Settings }        # WBP_Settings: settings stand screen (stats, music and sound switches)
using { HypeHUD.MonsterCard }     # WBP_MonsterCard: level up / sell a shelf monster
using { HypeHUD.Collection }      # WBP_Collection: monster book, one page per mutation
using { HypeHUD.WaveShop }        # WBP_WaveShop: buy a mutation wave for the belt
using { HypeHUD.FuseMachine }     # WBP_FuseMachine: fuse 3 monsters of a tier
using { HypeHUD.LabStore }        # WBP_LabStore: the V-Bucks Lab Store
using { HypeHUD.LabLooks }        # WBP_LabLooks: pick your lab look (opened from the Monster Book)
using { HypeHUD.Keypad }          # WBP_Keypad: type a code
using { HypeHUD.LuckySpin }       # WBP_LuckySpin: LUCKY SPIN panel (SPIN / BACK) under the 3D wheel

MakeMsg<localizes>(S:string):message = "{S}"
# Lab front sign with the owner's Fortnite name, like the reference's name board over each base.
LabSignMsg<localizes>(Who:agent, State:string):message = "{Who}'s LAB\n{State}"

ShelvesPerLab:int = 8

# Saved per player between sessions. Jars: one entry per shelf, -1 = empty, else
# Title * 1000000000 + Trait * 10000000 + (Species + 1) * 10000 + Rarity * 100 + Mutation.
# Once the game is public: only ever add fields, each with a default (Epic refuses anything else, and old saves must load).
lab_save := class<final><persistable>:
    Version:int = 1
    Cash:float = 500.0
    Rebirths:int = 0
    Jars:[]int = array{}
    Tier:int = 1            # slap strength from rebirths (1-4)
    Luck:int = 0
    Best:int = -1          # highest rarity ever bought (x2 milestone rewards)
    Boost:float = 0.0      # seconds of x2 money left
    Levels:[]int = array{}  # level per shelf, same order as Jars
    Found:[]int = array{}   # collection book: Species * 100 + Mutation for every monster ever owned, plus every finished goal (PageGoal, RarityGoal)
    SavedAt:float = 0.0     # Unix time of the last save (offline earnings)
    # V-Bucks credits bought but not used yet (the entitlement is consumed on purchase, so these must persist).
    PaidLevels:int = 0
    FuseUses:int = 0        # free fusions (Lucky Wheel or bought for 200 V-Bucks)
    Look:int = 0            # lab look in use: 0 plain, 1 Spiral, 2 Blood Moon, 3 Dragon Forge, 4 Toxic
    Pending:float = 0.0     # uncollected collect-pad money (a player can't be saved once they've left, so it's saved every SaveEvery s)
    SpinLeft:float = -1.0   # seconds until the next free spin; -1 = never saved (first join: FirstSpin)
    SpinsTaken:int = 0      # free spins taken (decides the 2nd-spin wait)
    LoginDay:int = 0        # UTC day number of the last join (daily streak)
    Streak:int = 0          # days in a row joined
    QuestDay:int = 0        # UTC day the quest progress belongs to
    QuestProg:[]int = array{}   # progress per daily quest (QuestGoals order)
    Traps:int = 0           # traps bought and not sprung yet (in hand + lying on the map)
    Redeemed:[]int = array{}    # codes already used
    Steals:int = 0          # monsters stolen in total (leaderboard)
    SpinPrize:int = -1      # wheel wedge won but not handed over yet (left while the wheel was turning)
    QueuedWaves:[]int = array{}   # bought mutation waves still waiting in a server queue (they follow you to the next server)
    # Item Shop (2026-12-22)
    Hands:[]int = array{}   # hands bought (ids 1-4; the slime hand is free)
    Hand:int = 0            # hand in use
    HasSpeed:logic = false
    HasTurret:logic = false
    Cloaks:int = 0          # Ghost Cloak uses left
    MusicOff:logic = false  # Settings switches (2026-12-23)
    SfxOff:logic = false
    FriendsIn:logic = false # Settings switch: party friends walk through your locked door

var Saves:weak_map(player, lab_save) = map{}

# 1234 -> "1.2K", 5600000 -> "5.6M"
Short(V:float):string =
    if (V >= 1000000000000.0) then OneDecimal(V / 1000000000000.0, "T")
    else if (V >= 1000000000.0) then OneDecimal(V / 1000000000.0, "B")
    else if (V >= 1000000.0) then OneDecimal(V / 1000000.0, "M")
    else if (V >= 1000.0) then OneDecimal(V / 1000.0, "K")
    else if (I := Floor[V]) then "{I}"
    else "0"

OneDecimal(V:float, Suffix:string):string =
    if (W := Floor[V], T := Floor[V * 10.0]) then "{W}.{T - W * 10}{Suffix}" else "?{Suffix}"

# The variant skin for mutation index M (jar_roll Mutations order); false for plain.
MutationMaterial(M:int)<transacts>:?material =
    case (M):
        1 => option{Materials.M_Mut_Radiant{}}
        2 => option{Materials.M_Mut_Toxic{}}
        3 => option{Materials.M_Mut_Frozen{}}
        4 => option{Materials.M_Mut_Molten{}}
        5 => option{Materials.MI_Mut_Shadow{}}
        6 => option{Materials.M_Mut_Ghost{}}
        7 => option{Materials.M_Mut_Cosmic{}}
        8 => option{Materials.M_Mut_Glitch{}}
        9 => option{Materials.M_Mut_Prism{}}
        10 => option{Materials.M_Mut_Candy{}}
        11 => option{Materials.MI_Mut_Crystal{}}
        12 => option{Materials.M_Mut_Crimson{}}
        _ => false

RarityMaterial(R:int):material =
    case (R):
        0 => Materials.MI_Aura_Common{}
        1 => Materials.MI_Aura_Uncommon{}
        2 => Materials.MI_Aura_Rare{}
        3 => Materials.MI_Aura_Epic{}
        4 => Materials.MI_Aura_Legendary{}
        5 => Materials.MI_Aura_Mythic{}
        7 => Materials.MI_Aura_Extraordinary{}
        8 => Materials.MI_Aura_Unknown{}
        _ => Materials.MI_Aura_Secret{}

# Valerie (47) has her own blood-red aura.
AuraMaterial(Roll:jar_roll):material =
    if (SpeciesOf(Roll) = 47) then Materials.MI_Aura_Valerie{} else RarityMaterial(Roll.Rarity)

NoProp()<transacts>:?creative_prop = false

# Lucky Wheel wedge weights, clockwise from the pointer (x2 5m, cash, x2 10m, +5 luck, x2 5m, +15 luck, x2 10m, x2 30m)
# zaiyh 2026-12-20: free Rebirth, Fusion and Mutation wedges replace the duplicate x2 wedges and +15 Luck. Sum = 100.
WheelWeights:[]int = array{30, 16, 20, 15, 2, 6, 6, 5}
WheelNames:[]string = array{"x2 money for 5 min!", "a CASH BAG!", "x2 money for 10 min!", "+5 LUCK!", "a FREE REBIRTH!", "a FREE FUSION!", "a FREE MUTATION!", "JACKPOT: x2 money for 30 min!"}

# Exact fusion odds (DoFuse), built from the same tables. FuseInfo in vbucks_store.verse says the same in fixed text.
FusionOddsText():string =
    var Total:float = 0.0
    for (M : Mutations) do set Total += M.Weight
    var Out:string = "Same tier 60%\nNext tier 30%\nNext tier + mutation 10%\n(each of the 12 equally likely)\n\nSame tier's mutation:\nnone"
    for (I -> M : Mutations, M.Weight > 0.0) do set Out += "{if (I > 0) then ", {M.Name}" else ""} {Pct(M.Weight * 100.0 / Total)}"
    set Out += "\n\nSecret and up, title:\nnone"
    for (I -> T : Titles) do set Out += "{if (I > 0) then ", {T.Name}" else ""} {Pct(T.Chance)}"
    Out

JarCost(J:jar_roll):float =
    Ti := if (T := Titles[J.Title]) then T.CostMult else 1.0
    if (R := Rarities[J.Rarity], M := Mutations[J.Mutation]) then R.Cost * M.Mult * Ti * (if (IsJar[J]) then JarPrice else 1.0) else 0.0

shelf_slot := class:
    var Roll:?jar_roll = false
    var Busy:logic = false          # its jar is being carried by a thief
    var Walking:logic = false       # walking home to its plinth: can't be stolen, earns nothing yet
    var WalkId:int = 0              # bumped to cancel a walk in progress
    var Level:int = 1               # level-up card; back to 1 when a new monster lands here
    var OpensIn:float = 0.0         # a Mystery Jar's seconds left; starts over in a thief's lab

lab := class:
    Index:int
    var Owner:?player = false
    var Pending:float = 0.0         # money waiting on the collect pad
    var Offline:float = 0.0         # how much of it is offline cash
    var Slots:[]shelf_slot = array{}
    var Locked:logic = false
    var LockLeft:int = 0
    var LockGen:int = 0             # bumped to cancel a running lock (owner left)
    var Thieves:int = 0             # monsters being carried out right now (heist alarm)
    var TurretLeft:float = 0.0            # seconds left on this lab's stun turret, 0 = none

belt_item := class:
    Index:int
    Bought:event() = event(){}
    var Roll:jar_roll = jar_roll{Rarity := 0, Mutation := 0}
    var Active:logic = false
    var Fx:[]creative_prop = array{}   # its monster's trait and mutation effects

queued_wave := struct:
    Who:player
    M:int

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

shop_open_handler := class:
    Game:monster_lab_game
    OnPress(A:agent):void = Game.StoreAgent(A)   # hub-middle store stall -> real V-Bucks Lab Store

wave_handler := class:
    Game:monster_lab_game
    OnPress(A:agent):void = Game.OpenWaves(A)

fuse_handler := class:
    Game:monster_lab_game
    OnPress(A:agent):void = Game.OpenFuse(A)

spin_handler := class:
    Game:monster_lab_game
    OnPress(A:agent):void = Game.OpenSpin(A)

# Back-wall stands in every lab (build: ML2_Stand<Kind><Lab>). Only the lab's owner can open them (zaiyh 2026-12-22: in someone else's lab you can only steal).
rebirth_handler := class:
    Game:monster_lab_game
    Lab:int
    OnPress(A:agent):void =
        Mine := Game.OwnLab(A, Lab)
        if (Mine?) then Game.OpenRebirth(A)

settings_handler := class:
    Game:monster_lab_game
    Lab:int
    OnPress(A:agent):void =
        Mine := Game.OwnLab(A, Lab)
        if (Mine?) then Game.OpenSettings(A)

shop_kiosk_handler := class:
    Game:monster_lab_game
    Lab:int
    OnPress(A:agent):void =
        Mine := Game.OwnLab(A, Lab)
        if (Mine?) then Game.OpenShop(A)

collect_handler := class:
    Game:monster_lab_game
    Lab:int
    OnPress(A:agent):void =
        Mine := Game.OwnLab(A, Lab)
        if (Mine?) then Game.OpenBook(A)

# A timed event: new sky, extra belt luck, more mutations and one featured mutation.
event_info := struct<computes>:
    Name:string
    Sky:int            # index into EventSkies
    Luck:int           # added to the belt's luck while it runs
    MutBoost:float
    Featured:int       # index into Mutations
    Pitch:string
    FeaturedTrait:int = 0   # index into Traits: Star Side drops it far more often and comes 2x as fast
    Belt:int = 0            # index into BeltMats: the belt's glow colour while it runs (0 = normal green)
    Strike:int = 0          # index into Traits: strikes hit random lab monsters and give them this trait (0 = none)
    Guest:int = -1          # a limited monster (EventOnly in jar_roll.verse): one as the event starts, then half of its Legendaries
    Boss:logic = false      # Spiral Lord comes over the wall (boss_fight.verse); ends early when he is beaten

Events:[]event_info = array:
    event_info{Name := "BLOOD MOON", Sky := 0, Luck := 150, MutBoost := 3.0, Featured := 12, Pitch := "CRIMSON monsters only appear now!", Belt := 1}
    event_info{Name := "TOXIC STORM", Sky := 1, Luck := 100, MutBoost := 4.0, Featured := 2, Pitch := "TOXIC monsters everywhere!", Belt := 2}
    # Demon is the special one: almost never on a normal day, the Star Side pours them out tonight. Sky 2 = a red sky (to add).
    event_info{Name := "DEMON NIGHT", Sky := 2, Luck := 0, MutBoost := 1.0, Featured := -1, FeaturedTrait := 9, Pitch := "DEMON monsters crawl out of the Star Side!", Belt := 3}
    # Strike events (zaiyh 2026-12-20): falling meteors / lightning hit monsters in the labs and give them the trait.
    event_info{Name := "METEOR SHOWER", Sky := 3, Luck := 50, MutBoost := 1.5, Featured := 7, Pitch := "Meteors make your monsters STARRY!", Belt := 4, Strike := 7}
    event_info{Name := "LAB LIGHTNING", Sky := 4, Luck := 50, MutBoost := 1.5, Featured := 8, Pitch := "Lightning makes your monsters ELECTRIFIED!", Belt := 5, Strike := 5}
    # Winter (zaiyh 2026-12-23): snow on the whole map (SnowCover), snowfall, a frozen belt.
    event_info{Name := "DEEP FREEZE", Sky := 7, Luck := 100, MutBoost := 4.0, Featured := 3, Pitch := "FROZEN monsters pour out and YETLING only comes now!", Belt := 7, Guest := 48}
    event_info{Name := "SPIRAL LORD", Sky := 6, Luck := 100, MutBoost := 2.0, Featured := 7, Pitch := "Slap his feet, jump his shockwaves, grab the mini universes!", Belt := 8, Boss := true}
    # Weekly, always last in the list (MeltIdx): never in the normal rotation.
    event_info{Name := "LAB MELTDOWN", Sky := 5, Luck := 300, MutBoost := 4.0, Featured := -1, Pitch := "EVERYTHING x2! A MYTHIC or SECRET now, a ??? halfway!", Belt := 6}

# The code pad: 4 digits, never starting with 0, each code once per player. Kind 0 = N cash, 1 = N luck, 2 = the wheel's wait is skipped,
# 3 = N free fusions. Taking a code out ends it; never reuse an old number (players who used it before would get nothing).
code_info := struct<computes>:
    Num:int
    Kind:int
    N:int = 1

CodeList:[]code_info = array:
    code_info{Num := 1000, Kind := 0, N := 25000}
    code_info{Num := 1313, Kind := 1, N := 5}
    code_info{Num := 7777, Kind := 2}
    code_info{Num := 3333, Kind := 3}

item_shop_handler := class:
    Game:monster_lab_game
    OnPress(A:agent):void = Game.OpenItems(A)

luck_handler := class:
    Game:monster_lab_game
    OnPress(A:agent):void = Game.OpenLuckShop(A)

monster_lab_game := class(creative_device):
    @editable ShelfButtons:[]button_device = array{}     # 8 labs x 8 plinths, lab-major
    @editable ShelfJars:[]creative_prop = array{}        # same order as ShelfButtons
    @editable Doors:[]barrier_device = array{}           # one per lab
    @editable Doors2:[]barrier_device = array{}          # upstairs door at the outside stairs, one per lab; same lock as Doors
    @editable LockPads:[]mutator_zone_device = array{}   # step on it to lock both doors: 8 downstairs, then the same 8 upstairs
    @editable ColorTags:[]billboard_device = array{}     # build_colortags.py: rarity-coloured tag pools, Common..Mythic
    @editable TagPoolSizes:[]int = array{50, 40, 30, 20, 14, 10}   # ColorTags per rarity, same order; others use the white tags
    @editable LockSigns:[]billboard_device = array{}     # over each door: OPEN / LOCKED 42s
    @editable HomeZones:[]mutator_zone_device = array{}  # covers the lab: deliver stolen jars here
    @editable CollectPads:[]mutator_zone_device = array{}
    @editable Spawners:[]player_spawner_device = array{}  # first 8 = in front of each lab (index = lab), rest = hub
    @editable MonsterCries:[]audio_player_device = array{}   # one cry per species, same order as MonsterNames (sfx/cries)
    @editable StealAlarm:audio_player_device = audio_player_device{}  # ML2_AudioAlarm: siren at a lab being robbed
    @editable StealAlarms:[]audio_player_device = array{}  # ML2_AudioAlarm0-7: one siren per lab (falls back to StealAlarm)
    @editable RareAlert:audio_player_device = audio_player_device{}   # heard by everyone when a hype monster spawns
    # Settings toggles: every audio device is "Can Be Heard By: Non-Registered Players Only", so registering a player mutes it for them.
    @editable MusicPlayer:audio_player_device = audio_player_device{}   # ML2_AudioMusic, loops Music_Lab
    var MusicOff:[player]logic = map{}
    var SfxOff:[player]logic = map{}
    @editable FriendBonus:float = 0.1     # extra money per party friend on the island (0.1 = +10% each), gone when they leave
    var FriendsIn:[player]logic = map{}   # Settings switch
    var FriendsHere:[player]int = map{}   # party friends on the island right now (FriendTick)
    @editable ShopButtons:[]button_device = array{}       # store stall counter: opens the Lab Store
    @editable ShopSigns:[]billboard_device = array{}      # sign over each shop button
    @editable BeltButtons:[]button_device = array{}
    @editable BeltJars:[]creative_prop = array{}          # now the glowing rarity ring under each monster
    @editable MonsterAssets:[]creative_prop_asset = array{}   # PB_Mon_<Name>, same order as MonsterNames
    @editable WalkAssets:[]creative_prop_asset = array{}      # PB_Mon_<Name>_Walk, same order
    # Variant skins are baked into prefabs (Props/Monsters/Variants): creative_prop.SetMaterial only reaches static meshes,
    # and the monsters are skeletal. Index = Species * 12 + Mutation - 1, mutation order as MutationMaterial.
    @editable VariantAssets:[]creative_prop_asset = array{}      # PB_Mon_<Name>_<Mutation>
    @editable VariantWalkAssets:[]creative_prop_asset = array{}  # PB_Mon_<Name>_Walk_<Mutation>
    MonAsset(Roll:jar_roll, Walk:logic)<transacts><decides>:creative_prop_asset =
        Sp := SpeciesOf(Roll)
        if (IsJar[Roll]) then JarProps[(Roll.Rarity - 2) * 3 + (if (Walk?) then 1 else 0)]
        else if (Roll.Mutation > 0, V := (if (Walk?) then VariantWalkAssets else VariantAssets)[Sp * 12 + Roll.Mutation - 1]) then V
        else (if (Walk?) then WalkAssets else MonsterAssets)[Sp]
    # Trait effects (zaiyh 2026-12-20): PB_Trait_<Name> = a particle-only prop (crown, sparkles, bubbles, ghost wisps,
    # sparks, flames, stars, Giant puff, Demon red aura + eyes), same order as Traits; index 0 (no trait) unused.
    @editable TraitFx:[]creative_prop_asset = array{}
    # Mystery Jar (blender/mystery_jar.py, uefn/build_mystery_jar.py): Rare..Extraordinary, three each: idle, walk, opening.
    @editable JarProps:[]creative_prop_asset = array{}
    @editable JarRattle:audio_player_device = audio_player_device{}   # ML2_AudioJarRattle, moved to the jar
    @editable JarBurst:audio_player_device = audio_player_device{}    # ML2_AudioJarBurst
    @editable JarChance:float = 0.05                      # share of Star Side spawns that are a jar: about one every 100 s
    @editable JarSecs:float = 60.0                        # seconds on the plinth before it opens
    JarBurstAt:float = 2.5                                # when the opening clip bursts (BURST in mystery_jar.py)
    var JarsOpen:int = 0
    # Lab looks: one PB_Look_<Theme> prop per lab per themed look, entry Lab * 4 + (Look - 1): Spiral, Blood Moon,
    # Dragon Forge, Toxic. Look 0 = plain (all hidden). Toxic is free (finish the Toxic page of the Monster Book).
    @editable LookKits:[]creative_prop = array{}
    @editable ShelfTags:[]billboard_device = array{}      # floating tag per plinth, same order as ShelfJars
    @editable BeltTags:[]billboard_device = array{}       # floating tag per belt slot
    @editable TitleTags:[]billboard_device = array{}      # build_titles.py: pre-coloured, Destroyer..Omnipotent
    @editable TitlePoolSizes:[]int = array{12, 8, 6, 4}   # TitleTags per title, same order
    @editable TitleUp:float = -45.0                       # puts the title on the tag's empty second line (measured in the editor)
    @editable TagHeight:float = 75.0                      # cm from the monster's head to the tag text centre
    @editable TagLift:float = 113.0                       # billboard text offset: 81 cm x the tag actors' 1.4 scale
    @editable TagCeilingZ:float = 1470.0                  # glass labs: inside a lab the tag text centre stays ~80 cm under the floor-2 slab (1552)
    @editable LabFrontY:float = 2452.0                    # |Y| past the lab fronts = inside a lab
    @editable SlowSprint:class_and_team_selector_device = class_and_team_selector_device{}   # puts players in Class 1 (sprint 1.2x)
    @editable HitCooldown:float = 0.8                     # s: a player can only be knocked back/stunned once per this
    @editable CarrySlow:movement_modulator_device = movement_modulator_device{}
    @editable SpeedBoost:movement_modulator_device = movement_modulator_device{}   # ML2_SpeedBoost: 1.6x for 8 s (hotbar Speed item)
    @editable BoostCooldown:float = 25.0                  # s between Speed item uses
    @editable BeltLength:float = 13200.0                 # the belt runs from this device along +X
    @editable BeltSeconds:float = 30.0
    # Star Side (zaiyh 2026-12-20): a star gate beside the belt; its path joins the main belt. Only traited monsters
    # (RollStar): fewer than the main belt, but this is where Legendary and up mostly come from. Empty StarGates = no Star Side.
    @editable StarGates:[]creative_prop = array{}         # the star gate mesh; monsters walk out of its front
    @editable StarMergeAt:float = 932.0                   # where the star lane turns into the main belt: distance along the main belt
    @editable StarEvery:float = 5.0                       # seconds between Star Side spawns (main belt: SpawnEvery); was 75, then 10; zaiyh 2026-12-23 "it needs to drop more"
    @editable SpawnEvery:float = 3.0
    @editable CarryHeight:float = 150.0
    @editable WalkSpeed:float = 250.0                    # cm/s, monsters walking home
    @editable LockSeconds:float = 60.0
    @editable LuckButtons:[]button_device = array{}      # Luck Lab in the hub: each opens the UPGRADE LUCK screen
    @editable LuckSign:billboard_device = billboard_device{}
    @editable LuckAmounts:[]int = array{1, 5, 10, 100}   # rows of the LuckShop screen, top to bottom
    @editable LuckBase:float = 100.0                     # price of luck point L = LuckBase * LuckGrowth^L
    @editable LuckGrowth:float = 1.06
    @editable SpinButtons:[]button_device = array{}      # Lucky Wheel in the hub
    @editable SpinSign:billboard_device = billboard_device{}
    @editable RebirthButtons:[]button_device = array{}   # ML2_StandRebirth<L>Btn
    @editable WaveButtons:[]button_device = array{}      # wave portal in the hub
    @editable FuseButtons:[]button_device = array{}      # fusion machine in the hub
    @editable WaveMinutes:float = 5.0        # how long a bought wave lasts
    @editable SettingsButtons:[]button_device = array{}  # ML2_StandSettings<L>Btn
    @editable CollectButtons:[]button_device = array{}   # ML2_StandCollect<L>Btn
    @editable ShopKioskButtons:[]button_device = array{} # ML2_StandShop<L>Btn: Rebirth Shop
    @editable ShopRebirths:int = 3
    @editable RebirthLuck:int = 10           # luck needed for rebirth 1; +RebirthLuckStep per rebirth after (zaiyh 2026-12-20)
    @editable RebirthLuckStep:int = 10
    @editable RebirthLockBonus:float = 10.0  # seconds of door lock added per rebirth
    @editable OfflineShare:float = 0.5       # offline cash: share of your income paid for time away
    @editable OfflineMaxHours:float = 12.0   # and for how long at most
    @editable WheelDisc:creative_prop = creative_prop{}   # SM_LuckyWheel disc on the Meshy stand; spins on its axle
    @editable WheelDir:float = -1.0                        # editor test: +45 deg about the axle moves wedge 7 to the pointer, so -1 lands wedge K
    @editable SpinSeconds:float = 6.0                       # sfx/wheel_sound.py ticks to this length: change both
    @editable WheelCam:gameplay_camera_fixed_point_device = gameplay_camera_fixed_point_device{}   # pulls you in while the screen is open
    @editable WheelSound:audio_player_device = audio_player_device{}
    @editable SpinEvery:float = 1800.0                   # seconds of play between free spins (zaiyh: 30 min)
    @editable FirstSpin:float = 0.0                      # first spin is free on join (zaiyh 2026-12-20)
    @editable SecondSpin:float = 900.0                   # then 15 min to the 2nd, then SpinEvery (30 min) each
    @editable RushFirst:float = 540.0                    # first MONEY RUSH about 9 min in, then about every 27 min
    @editable RushEvery:float = 1620.0
    @editable RushSeconds:float = 180.0
    @editable EventSkies:[]day_sequence_device = array{} # one sky per event, faded in while it runs
    @editable FirstEvent:float = 360.0                   # first event 6 min after the server starts
    @editable EventSeconds:float = 720.0                 # each event lasts 12 min
    @editable EventGap:float = 600.0                     # 10 min between events
    @editable BeltSegs:[]creative_prop = array{}         # the 13 belt pieces (PB_BeltSeg): their glow takes the event's colour
    @editable SkySign:?billboard_device = false          # giant countdown sign in the sky over the hub
    @editable MeteorProp:creative_prop_asset = DefaultCreativePropAsset   # PB_Meteor: falls on a monster in a METEOR SHOWER
    @editable BoltProp:creative_prop_asset = DefaultCreativePropAsset     # PB_Bolt: flashes on a monster in LAB LIGHTNING
    @editable BoardSigns:[]billboard_device = array{}    # live countdown on both sides of the Saturday board (uefn/saturday_board.py)
    @editable StrikeEvery:float = 45.0                   # one strike somewhere in the server this often during a strike event
    # Waves and events (wave_show.verse): props waiting under the map, three wave skies (Toxic, Frozen, Shadow) and the sounds.
    @editable BossSpot:vector3 = vector3{X := 12000.0, Y := 0.0, Z := 1152.0}   # where he fights (zaiyh picked C, 2026-12-23): over the end of the belt
    @editable BossSize:float = 16.0                      # 37 m tall; the statue behind the wall is 22
    @editable BossSeconds:float = 180.0                  # how long everyone has to beat him
    @editable BossSlaps:float = 90.0                     # slaps he takes from one player
    @editable BossPush:float = 16.0                      # his shockwave, m/s
    @editable BossStatue:creative_prop = creative_prop{} # the giant behind the wall; hidden while he is out
    @editable BossEnter:creative_prop_asset = DefaultCreativePropAsset
    @editable BossFight:creative_prop_asset = DefaultCreativePropAsset
    @editable BossFall:creative_prop_asset = DefaultCreativePropAsset
    @editable BossRing:creative_prop = creative_prop{}
    @editable UniverseDome:creative_prop = creative_prop{}   # the sky during his fight
    @editable SnowCover:creative_prop = creative_prop{}   # DEEP FREEZE: snow on the ground, roofs, trees and walls, one mesh (uefn/build_winter.py)
    @editable MiniUniverses:[]creative_prop = array{}
    @editable BossRoar:audio_player_device = audio_player_device{}
    @editable MiniGrab:audio_player_device = audio_player_device{}
    @editable WaveWall:creative_prop = creative_prop{}
    @editable Rain:creative_prop = creative_prop{}        # build_rain.py: blood, acid, fire, sparks, rain, slime, snow or ash, by look
    @editable RainSounds:[]audio_player_device = array{}  # rain, fire, wind loops
    @editable Geysers:[]creative_prop = array{}
    @editable ShowRocks:[]creative_prop = array{}
    @editable ShowBolts:[]creative_prop = array{}
    @editable WaveSkies:[]day_sequence_device = array{}
    @editable WaveSound:audio_player_device = audio_player_device{}
    @editable EventSound:audio_player_device = audio_player_device{}
    @editable RumbleSound:audio_player_device = audio_player_device{}
    @editable ThunderSound:audio_player_device = audio_player_device{}
    @editable MeteorSound:audio_player_device = audio_player_device{}
    @editable StrikeRoofZ:float = 2350.0                 # strikes land on the lab roof over the monster (the shelves are indoors)
    @editable MeltdownAt:float = 72000.0                 # weekly LAB MELTDOWN: seconds after Saturday 00:00 UTC (72000 = 20:00 UTC = 3 pm EST)
    @editable MeltdownSeconds:float = 1800.0             # it lasts 30 min
    @editable MeltdownTestAt:float = -1.0                # test only: >= 0 starts one meltdown this many seconds after the game starts
    @editable SellBack:float = 0.5                       # share of the price you get back when a buy replaces a monster
    @editable MaxHealth:float = 300.0                    # big pool: a hit never eliminates
    @editable KnockAt:float = 60.0                       # health at or below this = knocked out
    @editable KnockOutSeconds:float = 2.5
    @editable TierPush:[]float = array{9.0, 14.0, 20.0, 28.0}   # knockback, m/s, per rebirth tier; a hand uses its own number if that's higher
    @editable TierStun:[]float = array{0.5, 0.8, 1.1, 1.4}      # seconds
    @editable SlapReach:float = 300.0      # cm
    @editable SlapCooldown:float = 0.8     # seconds between slaps
    @editable SlapGrace:float = 3.0        # a slapped player can't be knocked again for this long (they still drop a monster)
    @editable SlapSound:audio_player_device = audio_player_device{}   # ML2_AudioSlap, moved to the hit
    var Gloves:[player]slap_glove = map{}
    var SlapReady:[player]float = map{}
    @editable PushLift:float = 6.0                              # upward m/s added to every knockback

    var Labs:[]lab = array{}
    var BeltItems:[]belt_item = array{}
    var ShelfHome:[]transform = array{}
    var LabOf:[player]int = map{}
    var Cash:[player]float = map{}
    var Rebirths:[player]int = map{}
    var Carrying:[agent]carry = map{}
    var BoostReady:[player]float = map{}                  # sim time the Speed item can be used again
    var Huds:[player]WBP_MonsterLabHUD = map{}
    # Bottom-right item bar (HUD ItemBar, playtest 2026-12-20): Input Trigger devices on Fortnite's Previous/Next Item
    # inputs (scroll wheel, LB/RB) move the highlight; the Fire trigger uses the picked item. -1 = the slap glove.
    @editable PrevItemTrigger:input_trigger_device = input_trigger_device{}   # Creative Input: Custom 9 (Previous Item)
    @editable NextItemTrigger:input_trigger_device = input_trigger_device{}   # Creative Input: Custom 10 (Next Item)
    @editable UseItemTrigger:input_trigger_device = input_trigger_device{}    # Creative Input: Custom 1 (Fire)
    var BarSel:[player]int = map{}   # HypeHUD widget (game-design/steal-tycoon/ui/)
    var BarItems:[player][]monster_bar_item = map{}
    var Shops:[player]WBP_MonsterShop = map{}
    var ShopOpen:[player]logic = map{}
    var Steals:[player]int = map{}
    var SpinPrize:[player]int = map{}
    var FxLive:int = 0                   # effect props alive now (see FxRoom)
    var Notices:[player]string = map{}
    var Tiers:[player]int = map{}
    var Luck:[player]int = map{}
    var Boost:[player]float = map{}      # seconds of x2 money left
    var SpinWait:[player]float = map{}   # seconds until the next free spin
    var FreeSpinsTaken:[player]int = map{}
    var WheelBusy:logic = false
    var SpinScreens:[player]WBP_LuckySpin = map{}
    var RebirthScreens:[player]WBP_Rebirth = map{}
    var SettingsScreens:[player]WBP_Settings = map{}
    var StandOpen:[player]logic = map{}      # one stand screen at a time
    var WaveScreens:[player]WBP_WaveShop = map{}
    var FuseScreens:[player]WBP_FuseMachine = map{}
    var FuseTier:[player]int = map{}
    # zaiyh 2026-12-20: three fixed waves, V-Bucks only (store rows 0..2 of the Waves tab, same order).
    WaveChoices:[]int = array{2, 3, 5}       # Toxic, Frozen, Shadow
    WaveNames:[]string = array{"TOXIC", "FROSTBITE", "VOID"}
    var WaveMut:int = -1                     # active wave's mutation, -1 = none (the belt is shared: everyone gets it)
    var WaveEnds:float = 0.0
    var CardScreens:[player]WBP_MonsterCard = map{}
    var BookScreens:[player]WBP_Collection = map{}
    var BookPage:[player]int = map{}
    var BookSub:[player]int = map{}
    var BookList:[player]int = map{}
    var LookScreens:[player]WBP_LabLooks = map{}   # which 6 variant tabs show on the left
    var BookFound:[player][]int = map{}          # collection codes, Species * 100 + Mutation
    var BookPct:[player]int = map{}          # % extra money from finished book goals (pages and rarities)
    var JoinedAt:[player]float = map{}       # session clock for the stats page
    var LoginDays:[player]int = map{}
    # Daily quests (2026-12-21): buy N belt monsters, steal N, collect your pad N times. Reset each UTC day.
    @editable QuestGoals:[]int = array{10, 2, 5}
    @editable QuestCollectSecs:float = 20.0   # a collect counts for the Collect quest when it holds this many seconds of income
    @editable QuestCash:float = 5000.0        # per quest, plus QuestMinutes of current income
    @editable QuestMinutes:float = 3.0
    @editable QuestBonusBoost:float = 600.0   # all 3 done: seconds of x2 money
    var QuestDay:[player]int = map{}
    var QuestProg:[player][]int = map{}
    # Item Shop (item_shop.verse has the prices)
    @editable ItemButtons:[]button_device = array{}      # Item Shop stall: opens the ITEM SHOP screen
    @editable ItemSign:?billboard_device = false         # ML2_ItemSign over the stall
    var ItemScreens:[player]WBP_ItemShop = map{}
    var OwnedHands:[player][]int = map{}
    var HandOn:[player]int = map{}
    var HasSpeed:[player]logic = map{}
    var HasTurret:[player]logic = map{}
    var TurretReady:[player]float = map{}   # sim time the next turret can go down
    var Cloaks:[player]int = map{}
    var TrapStock:[player]int = map{}       # in hand; the ones on the map are in PlacedTraps
    var PlacedTraps:[]placed_trap = array{}
    # Traps: put down anywhere except in someone else's lab. Whoever steps on one (not its owner or a friend let in) is stunned (TrapStun) and
    # drops what they carry; the trap is used up. Up to TrapMax on the map per player.
    @editable TrapProp:creative_prop_asset = DefaultCreativePropAsset   # PB_Trap
    @editable TrapStun:movement_modulator_device = movement_modulator_device{}   # ML2_TrapStun
    @editable TrapMax:int = 3
    @editable TurretSecs:float = 60.0
    @editable TurretWait:float = 120.0    # recharge once it runs out
    @editable ZapFreeze:float = 1.0       # seconds frozen by a zap
    @editable ZapSafe:float = 3.0         # then this long before the turret can zap them again
    @editable TurretTimers:[]billboard_device = array{}   # ML2_TurretTimer0-7: the countdown over each lab's turret
    @editable ZapSound:audio_player_device = audio_player_device{}   # ML2_AudioZap, moved to the hit
    var ZapSafeUntil:[player]float = map{}
    @editable CloakSecs:float = 10.0
    @editable CloakWait:float = 45.0      # from the moment it ends
    @editable GhostClass:class_and_team_selector_device = class_and_team_selector_device{}   # ML2_GhostSelector: class 2 = class 1 without a name tag
    @editable CloakSpeed:movement_modulator_device = movement_modulator_device{}   # ML2_CloakSpeed: 1.25x
    @editable CloakSound:audio_player_device = audio_player_device{}   # ML2_AudioCloak, moved to the puff
    var CloakEnd:[player]float = map{}      # sim time it runs out; 0 = visible
    var CloakReady:[player]float = map{}
    var CloakHeld:[player][]item_component = map{}   # what was put away, handed back at the end
    # Code keypad: ML2_CodeEnter opens the number pad on the screen. The codes are in CodeList.
    @editable CodeEnter:button_device = button_device{}   # ML2_CodeEnter
    @editable CodeSign:?billboard_device = false   # ML2_CodeSign on the kiosk screen
    var Redeemed:[player][]int = map{}
    var Streaks:[player]int = map{}
    @editable StreakCash:float = 2000.0      # login calendar cash days (1 and 4): this plus StreakMinutes of current income, times the day number
    @editable StreakMinutes:float = 5.0
    var SpinOpen:[player]logic = map{}
    var WheelAngle:float = 0.0           # degrees the disc has turned from WheelBase
    var WheelBase:rotation = IdentityRotation()
    var BestRarity:[player]int = map{}
    var LuckShops:[player]WBP_LuckShop = map{}
    var LuckOpen:[player]logic = map{}
    # V-Bucks Lab Store (vbucks_store.verse). Durables (VIP, lab looks) come back from Epic on every join.
    var Store:?lab_store = false
    var Vip:[player]logic = map{}
    var OwnedThemes:[player][]int = map{}    # 1 Spiral, 2 Blood Moon, 3 Dragon Forge
    var LookOf:[player]int = map{}
    var PaidLevels:[player]int = map{}
    var FuseUses:[player]int = map{}
    var WaveQueue:[]queued_wave = array{}    # bought waves waiting for the running one to end
    var StoreScreens:[player]WBP_LabStore = map{}
    var StoreTab:[player]int = map{}
    var StoreSel:[player]int = map{}     # row whose odds are on screen (random items need 2 presses)
    var EventNow:int = -1                # index into Events, -1 = none
    var NextEventAt:float = 0.0          # simulation time the next normal event starts
    var TestMeltDone:logic = false
    var GameStart:float = 0.0            # simulation time the game began: in a UEFN session the server is up minutes before that
    var EventLeft:float = 0.0
    var Stunned:[agent]logic = map{}
    var HitSubs:[agent][]cancelable = map{}   # damage/elimination subscriptions, replaced on each spawn (not stacked)
    var LastHit:[agent]float = map{}
    var ShelfMon:[]?creative_prop = array{}   # monster prop standing on each plinth
    var PoolUser:[]int = array{}   # per ColorTags entry: the tag key using it, -1 = free
    var KeyPool:[]int = array{}    # per tag key: its ColorTags index, -1 = its white tag
    var BeltMon:[]?creative_prop = array{}
    var TitleUser:[]int = array{}  # per TitleTags entry: the tag key using it, -1 = free
    var SmoothBelt:logic = true    # keyframed belt rides work here (Glide checks)
    var FxGlide:logic = true       # the same for the effects on belt monsters (GlideFx checks)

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
    # Like a showcase (zaiyh, playtest 5): every monster looks across the lab's middle aisle, which runs in from the door.
    ShelfRot(Idx:int)<transacts>:rotation =
        if (L := Quotient[Idx, ShelvesPerLab], Home := ShelfHome[Idx], D := Doors[L]):
            H := Home.Translation
            FaceTo(H, vector3{X := D.GetTransform().Translation.X, Y := H.Y, Z := H.Z})
        else IdentityRotation()
    # Floating tag over a monster's head: name, income, and price on the belt.
    # The billboard draws its text TagLift cm above the device (81 cm x its 1.4 scale), so subtract that: the text
    # centre sits TagHeight cm over this monster's own head (MonsterHeights), not near the ceiling (playtest 2026-12-20).
    TagAt(Pos:vector3, Roll:jar_roll)<transacts>:vector3 =
        Sz := (if (R := Rarities[Roll.Rarity]) then R.Scale else 1.0) * (if (Roll.Trait = 8) then 1.6 else 1.0)
        Head := (if (H := MonsterHeights[SpeciesOf(Roll)]) then H else 120.0) * Sz
        At := FeetAt(Pos) + vector3{X := 0.0, Y := 0.0, Z := Head + TagHeight - TagLift}
        if (Abs(Pos.Y) > LabFrontY, At.Z + TagLift > TagCeilingZ) then vector3{X := At.X, Y := At.Y, Z := TagCeilingZ - TagLift} else At
    # Tag keys: shelf index, then ShelfTags.Length + belt slot. A key shows its rarity's coloured tag when the pool has
    # one free, else its own white tag (ShelfTags/BeltTags). Secret has no pool: white.
    BeltKey(I:int)<transacts>:int = ShelfTags.Length + I
    WhiteTag(Key:int)<transacts>:?billboard_device =
        if (T := ShelfTags[Key]) then option{T}
        else if (T := BeltTags[Key - ShelfTags.Length]) then option{T}
        else false
    TagOf(Key:int)<transacts>:?billboard_device =
        if (I := KeyPool[Key], I >= 0, T := ColorTags[I]) then option{T} else WhiteTag(Key)
    TitleOf(Key:int)<transacts>:?billboard_device =
        var Found:?billboard_device = false
        for (I -> U : TitleUser, U = Key, T := TitleTags[I]) do set Found = option{T}
        Found
    ReleaseTitle(Key:int):void =
        for (I -> U : TitleUser, U = Key, T := TitleTags[I]):
            T.HideText()
            if (set TitleUser[I] = -1) {}
    # The title's own coloured line, or none: no title, or that pool is empty (the name then starts with the title instead).
    TakeTitle(Key:int, Title:int):?billboard_device =
        ReleaseTitle(Key)
        var Got:int = -1
        if (Title > 0):
            var Start:int = 0
            for (I := 0..Title - 2, N := TitlePoolSizes[I]) do set Start += N
            End := if (N := TitlePoolSizes[Title - 1]) then Start + N else Start
            for (I := Start..End - 1, Got < 0, U := TitleUser[I], U < 0) do set Got = I
            if (Got >= 0, set TitleUser[Got] = Key) {}
        if (T := TitleTags[Got]) then option{T} else false
    # Where every player stands, read once per server step however many tags and traps ask (it was once per tag per player).
    var SpotsAt:float = -1.0
    var SpotsNow:[]tuple(player, vector3) = array{}
    Spots()<transacts>:[]tuple(player, vector3) =
        Now := GetSimulationElapsedTime()
        if (Now > SpotsAt):
            set SpotsAt = Now
            set SpotsNow = for (P : GetPlayspace().GetPlayers(), Ch := P.GetFortCharacter[]) do (P, Ch.GetTransform().Translation)
        SpotsNow

    # A Fortnite billboard points one fixed way, so from beside the belt the tags were edge-on. Tags turn to the nearest player.
    FaceRot(At:vector3, Keep:rotation)<transacts>:rotation =
        var Best:float = 4000.0
        var Rot:rotation = Keep
        All := Spots()
        for (Who : All, Eye := Who(1), D := DistanceXY(Eye, At), D < Best, D > 60.0):
            set Best = D
            set Rot = MakeRotationFromYawPitchRollDegrees(RadiansToDegrees(ArcTan(Eye.Y - At.Y, Eye.X - At.X)) + 90.0, 0.0, 0.0)
        Rot
    # Tags of monsters standing in the labs (moving ones turn as they move). Only sends a move when the player has gone round ~12 degrees.
    FaceTags()<suspends>:void =
        loop:
            Sleep(0.4)
            Spots()   # read here: a read inside the test below is undone when the test fails
            for (L -> Lab : Labs, Lab.Owner?, S -> Slot : Lab.Slots, Roll := Slot.Roll?, not Slot.Busy?, not Slot.Walking?, Idx := L * ShelvesPerLab + S, Home := ShelfHome[Idx], T := TagOf(Idx)?):
                Now := T.GetTransform().Rotation
                if (Distance(FaceRot(Home.Translation, Now).GetLocalForward(), Now.GetLocalForward()) > 0.2) then spawn{ MoveTag(Idx, Home.Translation, Roll, 0.3) }
    # A belt tag's ride, in half-second steps so it can keep turning; every step aims at where the monster will be by then.
    RideTag(Key:int, Roll:jar_roll, From:vector3, To:vector3, Secs:float)<suspends>:void =
        T0 := GetSimulationElapsedTime()
        loop:
            Was := GetSimulationElapsedTime()
            Done := (Was - T0) / Secs
            if (Done >= 0.999) then break
            Next := Min(1.0, Done + 0.5 / Secs)
            MoveTag(Key, From + (To - From) * Next, Roll, Max(0.05, (Next - Done) * Secs))
            if (GetSimulationElapsedTime() <= Was) then Sleep(0.1)   # the move was refused
    # On the tag's second line, 5 cm in front of it: two signs in the same plane flicker black.
    TitleAt(Tag:vector3, Rot:rotation)<transacts>:transform =
        transform{Translation := Tag + vector3{X := 0.0, Y := 0.0, Z := TitleUp} - Rot.GetLocalRight() * 5.0, Rotation := Rot, Scale := vector3{X := 1.4, Y := 1.4, Z := 1.4}}
    # Moves a monster's floating text, with its title line if it has one.
    MoveTag(Key:int, Pos:vector3, Roll:jar_roll, Secs:float)<suspends>:void =
        At := TagAt(Pos, Roll)
        Rot := FaceRot(At, if (T := TagOf(Key)?) then T.GetTransform().Rotation else IdentityRotation())   # one angle for both signs
        sync:
            block:
                if (T := TagOf(Key)?) then T.MoveTo(At, Rot, Secs) else Sleep(Secs)
            block:
                if (T := TitleOf(Key)?):
                    To := TitleAt(At, Rot)
                    T.MoveTo(To.Translation, To.Rotation, Secs)
    ReleaseTag(Key:int):void =
        ReleaseTitle(Key)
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
    TagText(Roll:jar_roll, Price:logic, ?Lv:int = 1, ?TitleLine:logic = false):string =
        Pay := "+${Short(JarIncome(Roll) * LevelMult(Lv))}/s"
        Money := "{Pay}  {if (Price?) then "COST" else "WORTH"} ${Short(JarCost(Roll))}"
        Up := if (N := Floor[JarUp * 100.0 + 0.5]) then N else 0
        # a sign shows three lines at most, and a long name takes two: money and price share the last one (playtest 5: prices missing)
        if (IsJar[Roll], R := Rarities[Roll.Rarity]) then "{JarName(Roll)}\n{if (Roll.Species = CalJarSpecies) then "1 in 10: SECRET" else "{100 - Up}% {R.Name}, {Up}% rarer"}\n{if (Price?) then "COST" else "WORTH"} ${Short(JarCost(Roll))}"
        else if (TitleLine?) then "{ShortName(Roll)}\n \n{Money}"   # the empty line is where the title sign goes
        else "{JarLabel(Roll)}\n{Money}"
    ShowTag(Key:int, Roll:jar_roll, Pos:vector3, Price:logic, ?Lv:int = 1):void =
        Lent := TakeTag(Key, Roll.Rarity)
        if (T := Lent?):
            Line := TakeTitle(Key, Roll.Title)
            if (Ti := Line?):
                Ti.SetText(MakeMsg(TitleName(Roll)))
                if (Ti.TeleportTo[TitleAt(TagAt(Pos, Roll), FaceRot(Pos, T.GetTransform().Rotation))]) {}
                Ti.ShowText()
            T.SetText(MakeMsg(TagText(Roll, Price, ?Lv := Lv, ?TitleLine := if (Line?) then true else false)))
            if (T.TeleportTo[TagAt(Pos, Roll), FaceRot(Pos, T.GetTransform().Rotation)]) {}
            T.ShowText()
    # Each species' own cry, straight into these players' ears (the devices are Instigator Only, no distance fade): buying,
    # grabbing one to steal, getting it home. 2026-12-22: as quiet sounds in the world zaiyh never heard one.
    Cry(Roll:jar_roll, Who:[]agent):void =
        if (D := MonsterCries[SpeciesOf(Roll)]):
            for (A : Who, P := player[A], not SfxOff[P]?) do D.Play(P)
    # Worth fighting over: Legendary+, an Epic with a big mutation (x4+), or any Prism (x10).
    IsHype(Roll:jar_roll)<transacts>:logic =
        Mult := if (M := Mutations[Roll.Mutation]) then M.Mult else 1.0
        if (Roll.Trait = 9 or Roll.Rarity >= 4 or (Roll.Rarity >= 3 and Mult >= 4.0) or Mult >= 10.0) then true else false
    var LastRare:float = -100.0
    AnnounceRare(Roll:jar_roll):void =
        Now := GetSimulationElapsedTime()
        if (Roll.Rarity >= 5 or Now - LastRare >= 45.0):   # Legendaries come often now: one alert per 45 s, Mythic and up always
            set LastRare = Now
            RareAlert.Play()
            for (P : GetPlayspace().GetPlayers()) do Notify(P, "{JarLabel(Roll)} IS ON THE BELT! GRAB IT!")
    # A shelf tag shows the monster's levelled income (playtest 2026-12-20: it stayed at the level-1 figure).
    RefreshShelfTag(L:int, S:int):void =
        if (Lab := Labs[L], Slot := Lab.Slots[S], Roll := Slot.Roll?, T := TagOf(L * ShelvesPerLab + S)?):
            T.SetText(MakeMsg(TagText(Roll, false, ?Lv := Slot.Level, ?TitleLine := if (TitleOf(L * ShelvesPerLab + S)?) then true else false)))
    HideShelfTag(Idx:int):void =
        ReleaseTag(Idx)
    BeltRot()<transacts>:rotation = MakeRotationFromYawPitchRollDegrees(-90.0, 0.0, 0.0)

    # Some models are built a little turned (MonsterYaw in jar_roll.verse); this makes every one look straight along Rot.
    Aim(Roll:jar_roll, Rot:rotation)<transacts>:rotation =
        Yaw := if (Y := MonsterYaw[SpeciesOf(Roll)]) then Y else 0.0
        MakeRotationFromYawPitchRollDegrees(Yaw, 0.0, 0.0).RotateBy(Rot)

    SpawnMon(Roll:jar_roll, Pos:vector3, Rot:rotation):?creative_prop =
        if (Asset := MonAsset[Roll, false]):
            Sz := (if (R := Rarities[Roll.Rarity]) then R.Scale else 1.0) * (if (Roll.Trait = 8) then 1.6 else 1.0)   # 8 = Giant
            Result := SpawnProp(Asset, transform{Translation := FeetAt(Pos), Rotation := Aim(Roll, Rot), Scale := vector3{X := Sz, Y := Sz, Z := Sz}})
            if (not Result(0)?) then Print("ML spawn FAILED: {JarLabel(Roll)}, effects alive {FxLive}")
            Result(0)
        else false   # MonsterAssets not wired

    # A creative_prop plays one anim, so walking = swap to the PB_Mon_<Name>_Walk prop at the same spot, and back.
    SwapShelfMon(Idx:int, Roll:jar_roll, Walk:logic):void =
        if (M := ShelfMon[Idx]?, Asset := MonAsset[Roll, Walk]):
            X := M.GetTransform()
            M.Dispose()
            Result := SpawnProp(Asset, X)
            if (set ShelfMon[Idx] = Result(0)) {}
            AddFx(Roll, Result(0))

    # The trait effect rides along with its monster and goes away when the monster prop does (swap, sold, stolen).
    AddFx(Roll:jar_roll, Mon:?creative_prop, ?Rides:logic = false):[]creative_prop =
        var Made:[]creative_prop = array{}
        if (Roll.Trait > 0, Roll.Trait <> 8) then set Made += SpawnFx(Roll, Mon, Roll.Trait, Rides)   # 8 = Giant: its look is the 1.6x size
        # Variant particles reuse the closest trait effect (skin is the prefab); skipped when the trait already shows it.
        MutFx := if (T := MutationFxTrait[Roll.Mutation]) then T else 0
        if (MutFx > 0, MutFx <> Roll.Trait) then set Made += SpawnFx(Roll, Mon, MutFx, Rides)
        Made

    # Mutation -> trait effect: Radiant/Prism/Crystal sparkles, Toxic bubbles, Molten embers, Ghost haunt, Cosmic stars, Glitch sparks.
    MutationFxTrait:[]int = array{0, 2, 3, 0, 6, 0, 4, 7, 5, 2, 0, 2, 0}

    # Fortnite allows 100 spawned props per device, and monsters, traps and these effects share that. Effects only get what a
    # full set of monsters and traps leaves over, so a monster never fails to appear on a full server.
    # Belt slots in use: all 13, but 11 once all 8 labs are owned, so monsters and traps stay within the 100.
    BeltRoom()<transacts>:int =
        Owned := for (Lab : Labs, Lab.Owner?) do Lab
        Rest := 99 - Owned.Length * (ShelvesPerLab + TrapMax)
        Min(BeltButtons.Length, if (Rest >= 19) then Rest - 8 else Rest)   # 8 are kept for monster effects while there is room
    FxRoom()<transacts>:int =
        Owned := for (Lab : Labs, Lab.Owner?) do 1
        99 - BeltRoom() - Owned.Length * (ShelvesPerLab + TrapMax) - (if (BossLive?) then 2 else 0) - JarsOpen

    SpawnFx(Roll:jar_roll, Mon:?creative_prop, Trait:int, Rides:logic):[]creative_prop =
        var Made:[]creative_prop = array{}
        if (FxLive < FxRoom(), M := Mon?, Asset := TraitFx[Trait]):
            X := M.GetTransform()
            K := (if (H := MonsterHeights[SpeciesOf(Roll)]) then H else 120.0) / 120.0
            Result := SpawnProp(Asset, transform{Translation := X.Translation, Rotation := X.Rotation, Scale := X.Scale * K})
            if (Fx := Result(0)?):
                set Made = array{Fx}
                spawn{ FollowFx(M, Fx, Rides) }
        Made

    # Rides = on the belt: GlideFx moves it, this only takes it away with its monster.
    FollowFx(M:creative_prop, Fx:creative_prop, Rides:logic)<suspends>:void =
        set FxLive += 1
        var Was:vector3 = M.GetTransform().Translation
        loop:
            if (not M.IsValid[]) then break
            if (FxLive > FxRoom()) then break   # more players joined
            if (Rides?, FxGlide?):
                Sleep(0.1)
            else:
                X := M.GetTransform()
                Fxt := Fx.GetTransform()
                Moved := X.Translation - Was
                set Was = X.Translation
                if (Moved.Length() < 0.5, Distance(Fxt.Translation, X.Translation) < 1.0, Distance(Fxt.Rotation.GetLocalForward(), X.Rotation.GetLocalForward()) < 0.02):
                    Sleep(0.2)   # standing still: nothing to send (it was 10 moves a second per effect, forever)
                else:
                    # one step ahead, so the effect sits on a walking monster instead of trailing behind it
                    Ahead := if (Moved.Length() < 120.0) then X.Translation + Moved else X.Translation
                    Fx.MoveTo(Ahead, X.Rotation, 0.1)
        Fx.Dispose()
        set FxLive -= 1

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
        for (L := 0..Doors.Length - 1) do ShowLook(L, 0)   # every theme kit starts hidden
        for (T : TurretTimers) do T.HideText()
        for (T : ShelfTags) do T.HideText()
        for (T : ColorTags + TitleTags) do T.HideText()
        set TitleUser = for (T : TitleTags) do -1
        ListenBarTriggers()
        set PoolUser = for (T : ColorTags) do -1
        set KeyPool = for (K := 0..ShelfTags.Length + BeltTags.Length - 1) do -1
        set ShelfMon = for (J : ShelfJars) do NoProp()
        set BeltMon = for (J : BeltJars) do NoProp()
        for (D : Doors + Doors2) do D.Disable()
        for (I -> Z : LockPads, L := Mod[I, Doors.Length]) do Z.AgentEntersEvent.Subscribe(lab_handler{Game := Self, Lab := L}.OnLock)
        Print("ML lock: {LockPads.Length} pads, {Doors.Length}+{Doors2.Length} doors")
        for (B : ItemButtons):
            B.SetInteractionText(MakeMsg("Item Shop"))
            B.InteractedWithEvent.Subscribe(item_shop_handler{Game := Self}.OnPress)
        if (Sign := ItemSign?) then Sign.SetText(MakeMsg("ITEM SHOP"))
        CodeEnter.SetInteractionText(MakeMsg("Enter a code"))
        if (Cs := CodeSign?) then Cs.SetText(MakeMsg("CODES"))
        CodeEnter.InteractedWithEvent.Subscribe(OpenKeypad)
        for (Sign : LockSigns) do Sign.SetText(MakeMsg("EMPTY LAB"))
        for (B : LuckButtons):
            B.SetInteractionText(MakeMsg("Upgrade Luck"))
            B.InteractedWithEvent.Subscribe(luck_handler{Game := Self}.OnPress)
        LuckSign.SetText(MakeMsg("LUCK LAB"))
        for (B : SpinButtons):
            B.SetInteractionText(MakeMsg("Spin the Lucky Wheel"))
            B.InteractedWithEvent.Subscribe(spin_handler{Game := Self}.OnPress)
        SpinSign.SetText(MakeMsg("LUCKY WHEEL\nfirst spin FREE"))
        for (B : WaveButtons):
            B.SetInteractionText(MakeMsg("Mutation Waves"))
            B.InteractedWithEvent.Subscribe(wave_handler{Game := Self}.OnPress)
        for (B : FuseButtons):
            B.SetInteractionText(MakeMsg("Fusion Machine"))
            B.InteractedWithEvent.Subscribe(fuse_handler{Game := Self}.OnPress)
        for (L -> B : RebirthButtons):
            B.SetInteractionText(MakeMsg("Rebirth"))
            B.InteractedWithEvent.Subscribe(rebirth_handler{Game := Self, Lab := L}.OnPress)
        for (L -> B : SettingsButtons):
            B.SetInteractionText(MakeMsg("Settings"))
            B.InteractedWithEvent.Subscribe(settings_handler{Game := Self, Lab := L}.OnPress)
        for (L -> B : CollectButtons):
            B.SetInteractionText(MakeMsg("Collection"))
            B.InteractedWithEvent.Subscribe(collect_handler{Game := Self, Lab := L}.OnPress)
        for (L -> B : ShopKioskButtons):
            B.SetInteractionText(MakeMsg("Rebirth Shop"))
            B.InteractedWithEvent.Subscribe(shop_kiosk_handler{Game := Self, Lab := L}.OnPress)
        set WheelBase = WheelDisc.GetTransform().Rotation
        for (B : ShopButtons):
            B.InteractedWithEvent.Subscribe(shop_open_handler{Game := Self}.OnPress)
            B.SetInteractionText(MakeMsg("Open Lab Store"))
        for (Sign : ShopSigns) do Sign.HideText()   # the store has its name built on it
        for (L -> Z : HomeZones) do Z.AgentEntersEvent.Subscribe(lab_handler{Game := Self, Lab := L}.OnHome)
        for (I -> Z : CollectPads, L := Mod[I, Doors.Length]) do Z.AgentEntersEvent.Subscribe(lab_handler{Game := Self, Lab := L}.OnCollect)
        for (L := 0..Doors.Length - 1, S := 0..ShelvesPerLab - 1, B := ShelfButtons[L * ShelvesPerLab + S]):
            B.SetInteractionText(MakeMsg("Steal"))
            B.InteractedWithEvent.Subscribe(shelf_handler{Game := Self, Lab := L, Shelf := S}.OnPress)
        for (I -> B : BeltButtons):
            B.InteractedWithEvent.Subscribe(belt_handler{Game := Self, Index := I}.OnPress)
            Park(I)
        for (Sp : Spawners) do Sp.SpawnedEvent.Subscribe(OnSpawned)
        set Store = option{lab_store{Game := Self}}
        GetPlayspace().PlayerAddedEvent().Subscribe(OnPlayerAdded)
        GetPlayspace().PlayerRemovedEvent().Subscribe(OnPlayerRemoved)
        for (P : GetPlayspace().GetPlayers()) do OnPlayerAdded(P)
        for (Sky : EventSkies + WaveSkies) do Sky.Disable()
        spawn{ RunBelt() }
        spawn{ RunStarSide() }
        spawn{ JarLoop() }
        spawn{ EventLoop() }
        spawn{ FaceTags() }
        spawn{ ShowLoop() }
        spawn{ CheckWheel() }
        spawn{ SaveLoop() }
        spawn{ SignLoop() }
        spawn{ TrapLoop() }
        spawn{ RushLoop() }
        IncomeLoop()

    # In someone else's lab the only thing you can do is steal.
    OwnLab(A:agent, L:int):logic =
        if (P := player[A], LabOf[P] = L) then true
        else:
            if (P := player[A]) then Notify(P, "Not your lab: you can only steal here")
            false

    # ---------- players ----------
    var Joined:[player]logic = map{}

    # Runs for the players already here at the start AND for each one who joins; both can name the same player.
    OnPlayerAdded(P:player):void =
        if (not Joined[P]?, set Joined[P] = true):
            spawn{ EnsureBar(P) }
            spawn{ LoadPlayer(P) }

    # A returning player's save can turn up a moment after they do (Epic forum 2738498), and the first save we write would
    # then wipe it. So look for up to 2 s before treating someone as new. A save that's there is used at once.
    LoadPlayer(P:player)<suspends>:void =
        for (Try := 1..8, not Saves[P], P.IsActive[]) do Sleep(0.25)
        if (P.IsActive[]) then StartPlayer(P)

    StartPlayer(P:player):void =
        var Free:int = -1
        for (L -> Lab : Labs, Free < 0, not Lab.Owner?) do set Free = L
        if (Lab := Labs[Free]):
            Save := if (S := Saves[P]) then S else lab_save{}
            set Lab.Owner = option{P}
            set Lab.Pending = Save.Pending
            if (set LabOf[P] = Free) {}
            if (set LookOf[P] = Save.Look) {}
            spawn{ LookWhenReady(P, Free, Save.Look) }
            if (set Cash[P] = Save.Cash) {}
            if (set Rebirths[P] = Save.Rebirths) {}
            if (set JoinedAt[P] = GetSimulationElapsedTime()) {}
            if (set Tiers[P] = Save.Tier) {}
            if (set Luck[P] = Save.Luck) {}
            if (set Boost[P] = Save.Boost) {}
            if (set BestRarity[P] = Save.Best) {}
            if (set SpinWait[P] = (if (Save.SpinLeft >= 0.0) then Save.SpinLeft else FirstSpin)) {}   # no free spin on every rejoin
            if (set FreeSpinsTaken[P] = Save.SpinsTaken) {}
            if (set Steals[P] = Save.Steals, set SpinPrize[P] = -1) {}
            if (set PaidLevels[P] = Save.PaidLevels, set FuseUses[P] = Save.FuseUses) {}
            if (Sign := LockSigns[Free]) then Sign.SetText(LabSignMsg(P, "OPEN"))
            if (set BookFound[P] = Save.Found) {}
            LoadGoals(P)
            for (S -> Whole : Save.Jars, Whole >= 0, Ti := Quotient[Whole, 1000000000], Full := Mod[Whole, 1000000000], Tr := Quotient[Full, 10000000], Code := Mod[Full, 10000000], Sp := Quotient[Code, 10000] - 1, Rest := Mod[Code, 10000], Rar := Quotient[Rest, 100], Mut := Mod[Rest, 100], Home := ShelfHome[Free * ShelvesPerLab + S]):
                PlaceJar(Free, S, jar_roll{Rarity := Rar, Mutation := Mut, Species := Sp, Trait := Tr, Title := Ti}, Home.Translation, -1)
                if (Lv := Save.Levels[S], FreeLab := Labs[Free], Slot := FreeLab.Slots[S]) then set Slot.Level = Lv
                RefreshShelfTag(Free, S)
            if (Save.SavedAt > 0.0) then OfflineEarnings(P, Lab, GetSecondsSinceEpoch() - Save.SavedAt)
            DailyStreak(P, Free, Save)
            if (set QuestDay[P] = Save.QuestDay, set QuestProg[P] = Save.QuestProg, set Redeemed[P] = Save.Redeemed) {}
            QuestReset(P)
            if (set OwnedHands[P] = Save.Hands, set HandOn[P] = Save.Hand, set Cloaks[P] = Save.Cloaks, set TrapStock[P] = Save.Traps) {}
            if (set HasSpeed[P] = Save.HasSpeed, set HasTurret[P] = Save.HasTurret) {}
            if (G := Gloves[P]) then G.Wear(Save.Hand)   # the body can be there before the save is read
            if (set MusicOff[P] = Save.MusicOff) {}
            spawn{ StartMusic(P) }
            if (Save.SfxOff?) then ToggleSfx(P)
            if (set FriendsIn[P] = Save.FriendsIn) {}
            MakeHud(P)
            ListenBar(P)
            HideBaseHud(P)
            if (GoHome[P]) {}   # the body can be there before the save is read
            if (S := Store?) then spawn{ S.Join(P) }
            spawn{ InviteTip(P) }
            for (M : Save.QueuedWaves) do QueueWave(P, M)
            if (Save.SpinPrize >= 0) then GiveWedge(P, Save.SpinPrize)
            SavePlayer(P)   # now: leaving within 10 s must not replay the wave or the prize
        else:
            Print("[MonsterLab] no free lab for a player")

    OnPlayerRemoved(P:player):void =
        DropCarry(P)
        ClearTraps(P)
        if (S := Store?) then S.Leave(P)
        if (L := LabOf[P], Lab := Labs[L]):
            for (K -> C : Carrying, C.FromLab = L) do CancelCarry(K, C)   # else the next owner's monster gets overwritten, and the thief dupes it
            UnlockLab(L)
            set Lab.Owner = false
            set Lab.Pending = 0.0
            set Lab.Offline = 0.0
            RestoreLook(L)
            if (Sign := LockSigns[L]) then Sign.SetText(MakeMsg("EMPTY LAB"))
            for (S -> Slot : Lab.Slots):
                set Slot.Roll = false
                set Slot.Walking = false
                set Slot.WalkId += 1
                if (Jar := ShelfJars[L * ShelvesPerLab + S], not Slot.Busy?):
                    Jar.Hide()
                    HideShelfTag(L * ShelvesPerLab + S)
                    ClearShelfMon(L * ShelvesPerLab + S)
        # screens left open would block that player forever if the same player object rejoins
        if (set StandOpen[P] = false) {}
        if (set ShopOpen[P] = false) {}
        if (set Joined[P] = false, set Vip[P] = false, set MusicOff[P] = false, set SfxOff[P] = false, set FriendsIn[P] = false, set FriendsHere[P] = 0) {}   # all read again on a rejoin
        if (set SpinOpen[P] = false) {}
        if (set LuckOpen[P] = false) {}
        # their queued waves are in their save; they go with them
        set WaveQueue = for (Q : WaveQueue, Q.Who <> P) do Q
        # off the leaderboard (Ranked) and the save loop
        var KeptLabs:[player]int = map{}
        for (K -> V : LabOf, K <> P) do set KeptLabs = ConcatenateMaps(KeptLabs, map{K => V})
        set LabOf = KeptLabs

    OnSpawned(A:agent):void =
        if (FC := A.GetFortCharacter[]):
            SlowSprint.ChangeClass(A)
            H := hit_handler{Game := Self, Who := A}
            if (Old := HitSubs[A]) then for (Sub : Old) do Sub.Cancel()   # else "KNOCKED OUT!" repeats once per respawn
            NewSubs := array{FC.DamagedEvent().Subscribe(H.OnDamaged), FC.EliminatedEvent().Subscribe(H.OnEliminated)}
            if (set HitSubs[A] = NewSubs) {}
            FC.SetMaxHealth(MaxHealth)
            FC.SetHealth(MaxHealth)
            if (P := player[A]):
                spawn{ EnsureBar(P) }   # the hotbar empties on elimination
                spawn{ WearGlove(P, FC) }
                if (GoHome[P]) {}   # always start at your own lab's door

    GoHome(P:player)<transacts><decides>:void =
        X := Spawners[LabOf[P]].GetTransform()
        P.GetFortCharacter[].TeleportTo[X.Translation + vector3{X := 0.0, Y := 0.0, Z := 30.0}, X.Rotation]

    # Gives the item bar, retrying for ~10 s while the character's inventory is still being set up.
    EnsureBar(P:player)<suspends>:void =
        for (Try := 1..20):
            if (Have := BarItems[P], StillHeld[Have]) then return
            NewBar := GiveBarItems(P)
            if (NewBar.Length > 0, set BarItems[P] = NewBar) then return
            Sleep(0.5)

    # ---------- combat ----------
    OnHit(Who:agent, R:damage_result):void =
        DropCarry(Who)
        if (By := R.Instigator?, Hitter := By.GetInstigatorAgent[]) then EndCloak(Hitter)
        if (FC := Who.GetFortCharacter[]):
            if (FC.GetHealth() <= KnockAt):
                FC.SetHealth(MaxHealth)
                if (P := player[Who]) then Notify(P, "KNOCKED OUT!")
                spawn{ Stun(Who, FC, KnockOutSeconds, 0.0) }
            else if (Inst := R.Instigator?, Hitter := Inst.GetInstigatorAgent[], Hitter <> Who, HFC := Hitter.GetFortCharacter[]):
                T := if (HP := player[Hitter], Have := Tiers[HP]) then Have else 1
                KnockFrom(Who, FC, HFC.GetTransform().Translation, TierPush[T - 1] or 9.0, TierStun[T - 1] or 0.5, HitCooldown)

    # Knockback (m/s) plus a short stun. Ignored if Who was knocked less than Gap seconds ago.
    KnockFrom(Who:agent, FC:fort_character, From:vector3, Push:float, Secs:float, Gap:float):void =
        Now := GetSimulationElapsedTime()
        Prev := if (L := LastHit[Who]) then L else -100.0
        if (Now - Prev >= Gap, set LastHit[Who] = Now):
            D := FC.GetTransform().Translation - From
            Len := Sqrt(D.X * D.X + D.Y * D.Y)
            DX := if (Len > 1.0) then D.X / Len else 1.0
            DY := if (Len > 1.0) then D.Y / Len else 0.0
            FC.SetLinearVelocity(FromVector3(vector3{X := DX * Push, Y := DY * Push, Z := PushLift}))   # axis remap only
            spawn{ Stun(Who, FC, Secs, 0.3) }

    # ---------- slap glove (slap_glove.verse) ----------
    WearGlove(P:player, FC:fort_character)<suspends>:void =
        if (Old := Gloves[P], Old.Char = FC) then return   # one glove per character
        G := MakeSlapGlove(FC, Bank(HandOn, P))
        if (set Gloves[P] = G) {}
        G.Show(GloveOut(P))
        G.Run(P)

    SlapPicked(P:player):logic = if (S := BarSel[P], S >= 0) then false else true
    GloveOut(P:player):logic = if (Cloaked(P)?) then false else SlapPicked(P)

    # Fire with the glove out: it swings, and the closest player in front is knocked back and drops any monster.
    # Not while carrying: a thief must stay catchable (same rule as the speed item).
    # Lab walls and a locked laser door stop it (WallBetween), open doorways don't.
    Slap(P:player):void =
        Now := GetSimulationElapsedTime()
        Ready := if (R := SlapReady[P]) then R else 0.0
        if (Now >= Ready, FC := P.GetFortCharacter[], G := Gloves[P], set SlapReady[P] = Now + SlapCooldown):
            if (Carrying[P]):
                Notify(P, "Can't slap while carrying a monster")
            else:
                EndCloak(P)
                G.Slap()
                spawn{ SlapLand(P, FC) }

    # How hard P slaps: the hand, or the rebirth tier when that is stronger.
    SlapPush(P:player):float =
        T := if (Have := Tiers[P]) then Have else 1
        Max(if (Row := ItemRows[Bank(HandOn, P)]) then Row.Push else 0.0, if (Tier := TierPush[T - 1]) then Tier else 0.0)

    # The hit lands when the paw gets there, not when Fire is pressed.
    SlapLand(P:player, FC:fort_character)<suspends>:void =
        Sleep(SlapHitAt)
        if (FC.IsActive[], not Stunned[P]?):
            Me := FC.GetTransform()
            F := Me.Rotation.GetLocalForward()
            if (B := Boss?):
                His := B.Slapped(P, Me)
                if (His?) then return   # next to Spiral Lord everyone slaps him, not each other
            var Best:float = SlapReach
            var Hit:?player = false
            for (Q : GetPlayspace().GetPlayers(), Q <> P, QC := Q.GetFortCharacter[], QC.IsActive[]):
                D := QC.GetTransform().Translation - Me.Translation
                Len := Sqrt(D.X * D.X + D.Y * D.Y)
                if (Len < Best, Abs(D.Z) < 200.0, D.X * F.X + D.Y * F.Y >= Len * 0.5):   # within 60 degrees of straight ahead
                    Blocked := WallBetween(Me.Translation, Me.Translation + D)
                    if (not Blocked?):
                        set Best = Len
                        set Hit = option{Q}
            if (Q := Hit?, QC := Q.GetFortCharacter[]):
                At := QC.GetTransform().Translation
                DropCarry(Q)
                Id := Bank(HandOn, P)
                T := if (Have := Tiers[P]) then Have else 1
                if (Row := ItemRows[Id]) then KnockFrom(Q, QC, FC.GetTransform().Translation, SlapPush(P), Max(Row.Stun, TierStun[T - 1] or 0.0), SlapGrace)   # rebirths make weak hands stronger
                if (SlapSound.TeleportTo[At, IdentityRotation()]) {}
                SlapSound.Play()
                spawn{ SlapSplat(P, FromVector3(At), ?Tint := HandTint(Id)) }

    # Lab L's inside: a closed box 20.5 m wide and 16 m deep behind its 2.9 m doorway (traced in the level).
    Inside(L:int, At:vector3)<transacts>:logic =
        Door := DoorPoint(L, 0.0)
        Deep := (Door.Y - At.Y) * DoorSide(L)
        if (Abs(At.X - Door.X) < 1004.0, Deep > 20.0, Deep < 1580.0) then true else false

    # True when a lab's wall or its locked laser door is between two spots.
    # shortcut: two players outside at a lab's corner count as clear; trace the wall if that ever matters.
    WallBetween(A:vector3, B:vector3):logic =
        var Wall:logic = false
        for (L := 0..Doors.Length - 1, Lab := Labs[L], Inside(L, A) <> Inside(L, B)):
            Door := DoorPoint(L, 0.0)
            DeepA := (Door.Y - A.Y) * DoorSide(L)
            DeepB := (Door.Y - B.Y) * DoorSide(L)
            CrossX := if (T := (DeepA - 20.0) / (DeepA - DeepB), T >= 0.0, T <= 1.0) then A.X + (B.X - A.X) * T else Door.X + 9999.0
            if (Lab.Locked? or Abs(CrossX - Door.X) > 145.0) then set Wall = true
        Wall

    # ---------- stun turret (stun_turret.verse) ----------
    # Bar item TURRET: stand in your own lab and press Fire. It drops in front of you and runs for TurretSecs, then
    # recharges for TurretWait. Bought once in the Item Shop.
    # It turns to the closest intruder in the lab, carrying or not, and zaps: they drop their monster, freeze for ZapFreeze
    # seconds, then can't be zapped for ZapSafe seconds.
    PlaceTurret(P:player):void =
        if (not HasTurret[P]?) then Notify(P, "Buy the Stun Turret at the ITEM SHOP")
        else if (FC := P.GetFortCharacter[], L := LabOf[P], Lab := Labs[L], not Stunned[P]?):
            Me := FC.GetTransform()
            if (Lab.TurretLeft > 0.0):
                Notify(P, "Your turret is still on ({SecsText(Lab.TurretLeft)})")
            else if (not Inside(L, Me.Translation)?):
                Notify(P, "Stand inside your lab to place your turret")
            else if (R := TurretReady[P], GetSimulationElapsedTime() < R):
                Notify(P, "Turret recharging, ready in {SecsText(R - GetSimulationElapsedTime())}")
            else:
                Spot := TurretSpot(L, Me)
                Made := MakeTurret(P, FromTransform(TurretAt(Spot, YawTo(Spot, DoorPoint(L, 0.0)))))
                if (T := Made?, set TurretReady[P] = GetSimulationElapsedTime() + TurretSecs + TurretWait):
                    set Lab.TurretLeft = TurretSecs
                    spawn{ RunTurret(L, P, T, Spot) }
                    Notify(P, "STUN TURRET ON! It zaps anyone who enters your lab")
                else:
                    Notify(P, "The turret didn't start, try again")

    # 1.5 m in front of the player, kept in the clear middle of the lab: off the plinths, collect pads, back stands and doorway
    # (traced in the level). If that lands on the player, the next direction round is used, so there is always a spot.
    TurretSpot(L:int, Me:transform)<transacts>:vector3 =
        Door := DoorPoint(L, 0.0)
        Facing := YawTo(vector3{}, Me.Rotation.GetLocalForward())
        var Spot:vector3 = Door
        var Clear:logic = false
        for (Turn : array{0.0, 45.0, -45.0, 90.0, -90.0, 135.0, -135.0, 180.0}, not Clear?):
            Want := Me.Translation + MakeRotationFromYawPitchRollDegrees(Facing + Turn, 0.0, 0.0).GetLocalForward() * 150.0
            Deep := Clamp((Door.Y - Want.Y) * DoorSide(L), 320.0, 1150.0)
            set Spot = vector3{X := Clamp(Want.X, Door.X - 260.0, Door.X + 260.0), Y := Door.Y - Deep * DoorSide(L), Z := Door.Z - 1.5}   # lab floor
            if (FlatGap(Spot, Me.Translation) > 100.0) then set Clear = true
        Spot

    FlatGap(A:vector3, B:vector3)<transacts>:float = Sqrt((A.X - B.X) * (A.X - B.X) + (A.Y - B.Y) * (A.Y - B.Y))
    YawTo(A:vector3, B:vector3)<transacts>:float = RadiansToDegrees(ArcTan(B.Y - A.Y, B.X - A.X))
    TurretAt(Spot:vector3, Yaw:float)<transacts>:transform =
        transform{Translation := Spot, Rotation := MakeRotationFromYawPitchRollDegrees(Yaw, 0.0, 0.0), Scale := vector3{X := 1.0, Y := 1.0, Z := 1.0}}
    SecsText(Secs:float):string = if (N := Ceil[Secs]) then "{N}s" else "0s"

    # Closest player in the lab it may zap now, or false. The height check skips anyone up on the roof.
    TurretTarget(L:int, Owner:player, Spot:vector3):?player =
        Now := GetSimulationElapsedTime()
        var Best:float = 99999.0
        var Found:?player = false
        All := Spots()
        for (Who : All, Q := Who(0), At := Who(1), Q <> Owner, Abs(At.Z - Spot.Z) < 400.0, Inside(L, At)?, QC := Q.GetFortCharacter[], QC.IsActive[], not Welcome(Owner, Q)?):
            Safe := if (S := ZapSafeUntil[Q]) then S else 0.0
            Gap := FlatGap(At, Spot)
            if (Now >= Safe, Gap < Best):
                set Best = Gap
                set Found = option{Q}
        Found

    RunTurret(L:int, P:player, T:stun_turret, Spot:vector3)<suspends>:void =
        DoorYaw := YawTo(Spot, DoorPoint(L, 0.0))
        End := GetSimulationElapsedTime() + TurretSecs
        var Yaw:float = DoorYaw
        var Prev:float = GetSimulationElapsedTime()
        var Shown:string = ""
        if (Sign := TurretTimers[L]):   # at 1.5 size it draws its text 1.7 m above itself, so this puts it just over the jar
            if (Sign.TeleportTo[Spot + vector3{X := 0.0, Y := 0.0, Z := 35.0}, Sign.GetTransform().Rotation]) {}
            Sign.ShowText()
        loop:
            Now := GetSimulationElapsedTime()
            Dt := Now - Prev
            set Prev = Now
            if (Now < End, Lab := Labs[L], Lab.Owner? = P) then set Lab.TurretLeft = End - Now else break   # time's up, or the owner left
            Text := SecsText(End - Now)
            if (Text <> Shown, Sign := TurretTimers[L]):
                set Shown = Text
                Sign.SetText(MakeMsg(Text))
            Target := TurretTarget(L, P, Spot)
            if (Q := Target?, QC := Q.GetFortCharacter[]):
                At := QC.GetTransform().Translation
                Off := TurnGap(Yaw, YawTo(Spot, At))
                set Yaw += Clamp(Off, -400.0 * Dt, 400.0 * Dt)
                if (Abs(Off) < 12.0) then ZapPlayer(P, Q, QC, Spot, Yaw)
            else:   # nobody to zap: it watches the door
                set Yaw += Clamp(TurnGap(Yaw, DoorYaw + 35.0 * Sin(Now * 1.3)), -120.0 * Dt, 120.0 * Dt)
            T.Aim(FromTransform(TurretAt(Spot, Yaw)))
            Sleep(0.0)
        T.Remove()
        if (Sign := TurretTimers[L]) then Sign.HideText()
        if (Lab := Labs[L]) then set Lab.TurretLeft = 0.0

    # Degrees to turn from A to B the short way round.
    TurnGap(A:float, B:float)<transacts>:float =
        var D:float = B - A
        loop:
            if (D > 180.0) then set D -= 360.0
            else if (D < -180.0) then set D += 360.0
            else break
        D

    ZapPlayer(P:player, Q:player, QC:fort_character, Spot:vector3, Yaw:float):void =
        if (set ZapSafeUntil[Q] = GetSimulationElapsedTime() + ZapFreeze + ZapSafe) {}
        At := QC.GetTransform().Translation
        From := Spot + MakeRotationFromYawPitchRollDegrees(Yaw, 0.0, 0.0).GetLocalForward() * 80.0 + vector3{X := 0.0, Y := 0.0, Z := 80.0}   # the spark ball
        Pitch := RadiansToDegrees(ArcTan(At.Z - From.Z, FlatGap(From, At)))
        Long := Distance(From, At) / 100.0   # SM_ZapBolt is 1 m long
        Frames := for (K := 0..4):
            FromTransform(transform{Translation := From, Rotation := MakeRotationFromYawPitchRollDegrees(YawTo(From, At), Pitch, K * 73.0), Scale := vector3{X := Long, Y := 1.0, Z := 1.0}})
        spawn{ ZapBolt(P, Frames) }
        spawn{ SlapSplat(P, FromVector3(At), ?Tint := MakeColorFromSRGB(0.35, 0.9, 1.0)) }
        if (ZapSound.TeleportTo[At, IdentityRotation()]) {}
        ZapSound.Play()
        DropCarry(Q)
        spawn{ Stun(Q, QC, ZapFreeze, 0.0) }
        Notify(Q, "ZAPPED by a stun turret!")
        Notify(P, "Your turret zapped an intruder!")

    # ---------- ghost cloak ----------
    # Bar item CLOAK: invisible for CloakSecs. A grab, a slap or any hit ends it early (EndCloak in StartCarry, Slap and
    # DropCarry). Turrets, slaps and locked doors work on an invisible player as on anyone else.
    Cloaked(P:player)<transacts>:logic = if (E := CloakEnd[P], E > 0.0) then true else false

    UseCloak(P:player):void =
        Now := GetSimulationElapsedTime()
        if (Cloaked(P)?) then Notify(P, "You're already invisible")
        else if (Carrying[P]) then Notify(P, "Can't hide while carrying a monster")
        else if (R := CloakReady[P], Now < R) then Notify(P, "Ghost Cloak ready in {SecsText(R - Now)}")
        else if (Bank(Cloaks, P) <= 0) then Notify(P, "No Ghost Cloaks left. Buy more at the ITEM SHOP")
        else if (not Stunned[P]?, FC := P.GetFortCharacter[], FC.IsActive[], N := Cloaks[P], set Cloaks[P] = N - 1, set CloakEnd[P] = Now + CloakSecs):
            spawn{ RunCloak(P, FC) }
            SavePlayer(P)

    RunCloak(P:player, FC:fort_character)<suspends>:void =
        CloakPuff(P, FC)
        FC.Hide()
        SwitchClass(P, FC, GhostClass)
        SpeedBoost.Deactivate(P)   # invisible at 1.6x can't be caught
        CloakSpeed.Activate(P)
        Held := PutAway(P)
        Print("ML cloak: on, put {Held.Length} held items away")   # 0 with something still floating in the air = this failed
        if (set CloakHeld[P] = Held) {}
        Notify(P, "You're INVISIBLE! Grabbing or slapping ends it")
        var Shown:string = ""
        loop:
            End := if (E := CloakEnd[P]) then E else 0.0
            Left := End - GetSimulationElapsedTime()
            if (Left <= 0.0 or not FC.IsActive[]) then break
            PutAway(P)   # scrolling can pull a weapon out again
            Text := SecsText(Left)
            if (Text <> Shown):
                set Shown = Text
                ShowBar(P)
            Sleep(0.1)
        EndCloak(P)

    EndCloak(A:agent):void =
        if (P := player[A], Cloaked(P)?, set CloakEnd[P] = 0.0, set CloakReady[P] = GetSimulationElapsedTime() + CloakWait):
            CloakSpeed.Deactivate(P)
            if (FC := P.GetFortCharacter[], FC.IsActive[]):   # knocked out: OnSpawned sets the class and a new body is visible
                SwitchClass(P, FC, SlowSprint)
                FC.Show()
                CloakPuff(P, FC)
            if (Held := CloakHeld[P]) then for (I : Held) do I.Equip()
            ShowBar(P)
            Notify(P, "You're visible again")

    # A class change may reset health to the class's own maximum, so put both back.
    SwitchClass(P:player, FC:fort_character, To:class_and_team_selector_device):void =
        Health := FC.GetHealth()
        To.ChangeClass(P)
        FC.SetMaxHealth(MaxHealth)
        FC.SetHealth(Health)

    CloakPuff(P:player, FC:fort_character):void =
        At := FC.GetTransform().Translation
        spawn{ GhostPuff(P, FromVector3(At)) }
        if (CloakSound.TeleportTo[At, IdentityRotation()]) {}
        CloakSound.Play()

    # Freezes in place after the knockback has had Delay seconds to carry them.
    Stun(Who:agent, FC:fort_character, Secs:float, Delay:float)<suspends>:void =
        if (Stunned[Who]) then return
        if (set Stunned[Who] = true) {}
        Sleep(Delay)
        if (FC.IsActive[]) then FC.PutInStasis(stasis_args{AllowTurning := true, AllowFalling := true, AllowEmotes := false})
        Sleep(Secs)
        if (FC.IsActive[]) then FC.ReleaseFromStasis()
        var Kept:[agent]logic = map{}
        for (K -> V : Stunned, K <> Who) do set Kept = ConcatenateMaps(Kept, map{K => V})
        set Stunned = Kept

    # Speed item: a short sprint burst, not while carrying a monster (thieves must stay catchable).
    UseSpeed(P:player):void =
        Now := GetSimulationElapsedTime()
        if (not HasSpeed[P]?) then Notify(P, "Buy the Speed Boost at the ITEM SHOP")
        else if (Carrying[P]) then Notify(P, "No speed boost while carrying a monster")
        else if (Cloaked(P)?) then Notify(P, "No speed boost while invisible")
        else if (R := BoostReady[P], Now < R):
            Left := if (C := Ceil[R - Now]) then C else 1
            Notify(P, "Speed boost ready in {Left}s")
        else if (set BoostReady[P] = Now + BoostCooldown):
            SpeedBoost.Activate(P)
            Notify(P, "SPEED BOOST!")

    # ---------- screens ----------
    NoScreen(P:player)<transacts><decides>:void =
        not StandOpen[P]?
        not ShopOpen[P]?
        not SpinOpen[P]?
        not LuckOpen[P]?

    # Every open screen also waits for this, so nothing keeps running (or answers twice after a rejoin) once its player has left.
    UntilGone(P:player)<suspends>:void =
        loop:
            if (not P.IsActive[]) then break
            Sleep(1.0)

    # ---------- x2 money ----------
    # Boost time stacks: two 10-minute boosts = 20 minutes of x2.
    AddBoost(P:player, Secs:float, Why:string):void =
        Have := if (B := Boost[P]) then B else 0.0
        if (set Boost[P] = Have + Secs):
            Mins := if (F := Floor[Secs / 60.0]) then F else 0
            Notify(P, "x2 MONEY +{Mins} min! ({Why})")

    # Best rarity ever owned (stats page). No x2 for buying (zaiyh 2026-12-22: too much x2 finishes the game too quick).
    Milestone(P:player, Rarity:int):void =
        Had := if (B := BestRarity[P]) then B else -1
        if (Rarity > Had, set BestRarity[P] = Rarity) {}

    # MONEY RUSH: x2 for everyone in the server at a random moment now and then (zaiyh 2026-12-22).
    RushLoop()<suspends>:void =
        Sleep(GetRandomFloat(RushFirst * 0.6, RushFirst * 1.4))
        loop:
            for (P : GetPlayspace().GetPlayers()) do AddBoost(P, RushSeconds, "MONEY RUSH")
            Sleep(GetRandomFloat(RushEvery * 0.7, RushEvery * 1.3))

    # One button opens one screen (LESSONS.md): the panel sits low so the 3D wheel above stays in view.
    OpenSpin(A:agent):void =
        if (P := player[A], NoScreen[P], PUI := GetPlayerUI[P], set SpinOpen[P] = true):
            W := if (Old := SpinScreens[P]) then Old else WBP_LuckySpin{}
            if (set SpinScreens[P] = W) {}
            FillSpin(P, W, "")
            PUI.AddWidget(W, player_ui_slot{InputMode := ui_input_mode.All})
            WheelCam.AddTo(P)
            spawn{ SpinLoop(P, W) }

    FillSpin(P:player, W:WBP_LuckySpin, Msg:string):void =
        Wait := if (X := SpinWait[P]) then X else 0.0
        Left := if (F := Ceil[Wait]) then F else 0
        Mins := if (Q := Quotient[Left, 60]) then Q else 0
        Secs := Left - Mins * 60
        Pad := if (Secs < 10) then "0" else ""
        set W.SpinInfo = MakeMsg(if (Wait > 0.0) then "Free spin in {Mins}:{Pad}{Secs}" else "FREE SPIN READY!")
        set W.SpinReady = if (Wait > 0.0) then false else true
        if (Msg <> "") then set W.SpinResult = MakeMsg(Msg)

    SpinLoop(P:player, W:WBP_LuckySpin)<suspends>:void =
        set W.SpinResult = MakeMsg("Spin for x2 money, luck or cash!")
        var Open:logic = true
        loop:
            if (not Open?) then break
            Pick := race:
                block:
                    UntilGone(P)
                    0
                block:
                    W.SpinBtnClick.Await()
                    1
                block:
                    W.BackBtnClick.Await()
                    0
                block:
                    Sleep(1.0)      # keeps the countdown ticking
                    2
            if (Pick = 0) then set Open = false
            else if (Pick = 1) then FillSpin(P, W, SpinPressed(P))
            else FillSpin(P, W, "")
        if (P.IsActive[]) then WheelCam.RemoveFrom(P)
        if (PUI := GetPlayerUI[P]) then PUI.RemoveWidget(W)
        if (set SpinOpen[P] = false) {}

    SpinPressed(P:player):string =
        Wait := if (X := SpinWait[P]) then X else 0.0
        if (Wait > 0.0):
            "Not ready yet - come back when the timer hits 0"
        else if (WheelBusy?):
            "The wheel is already spinning, wait a moment!"
        else if (Taken := Bank(FreeSpinsTaken, P), set FreeSpinsTaken[P] = Taken + 1, set SpinWait[P] = (if (Taken = 0) then SecondSpin else SpinEvery)):
            set WheelBusy = true
            spawn{ SpinWheel(P, PickWedge()) }
            "Spinning..."
        else:
            ""

    # Wedge K is centred K*45 deg clockwise from the pointer (see blender/wheel_face.py). Weights sum to 100.
    PickWedge()<transacts>:int =
        var Roll:int = GetRandomInt(1, 100)
        var Pick:int = 7
        var Found:logic = false
        for (I -> W : WheelWeights):
            if (not Found?):
                set Roll -= W
                if (Roll <= 0):
                    set Pick = I
                    set Found = true
        Pick

    # Where the disc points after turning A degrees from its start.
    WheelAt(A:float)<transacts>:rotation = WheelBase.RotateBy(MakeRotation(WheelBase.GetLocalRight(), DegreesToRadians(A * WheelDir)))

    WheelWindUp:float = 22.0
    var WheelSign:float = 0.0    # 1 or -1 once CheckWheel has seen the smooth animation work, 0 = turn it in small MoveTo steps

    WheelKey(Turn:float, Secs:float):keyframe_delta =
        keyframe_delta{DeltaLocation := vector3{X := 0.0, Y := 0.0, Z := 0.0}, DeltaRotation := MakeRotation(WheelBase.GetLocalRight(), DegreesToRadians(Turn * WheelDir * WheelSign)), DeltaScale := vector3{X := 1.0, Y := 1.0, Z := 1.0}, Time := Secs, Interpolation := InterpolationTypes.Linear}

    # Fortnite draws a prop animation on every frame (MoveTo only moves on server ticks), but whether its turns go this way round or the
    # other can't be seen in the editor. So the wheel nudges itself 20 degrees once at the start and looks where it ended up.
    CheckWheel()<suspends>:void =
        Sleep(3.0)
        Pos := WheelDisc.GetTransform().Translation
        if (not WheelBusy?, C := WheelDisc.GetAnimationController[]):
            set WheelBusy = true
            set WheelSign = 1.0
            C.SetAnimation(array{WheelKey(20.0, 0.2)}, ?Mode := animation_mode.OneShot)
            C.Play()
            Sleep(1.0)
            Now := WheelDisc.GetTransform().Rotation.GetLocalUp()
            Right := Distance(Now, WheelAt(20.0).GetLocalUp())
            Wrong := Distance(Now, WheelAt(-20.0).GetLocalUp())
            set WheelSign = if (Right < 0.05) then 1.0 else if (Wrong < 0.05) then -1.0 else 0.0
            if (WheelDisc.TeleportTo[Pos, WheelBase]) {}
            set WheelBusy = false
        Print("ML wheel: smooth turn {WheelSign}")

    # The disc turns on its own axle (mesh local Y) with an ease-out over SpinSeconds and stops inside wedge K.
    # Steps stay under 180 deg so it never takes the short way round.
    SpinWheel(P:player, K:int)<suspends>:void =
        if (set SpinPrize[P] = K) {}
        SavePlayer(P)   # spin spent, prize kept: leaving mid-spin can't lose a bought spin
        Pos := WheelDisc.GetTransform().Translation
        Jitter := GetRandomFloat(-14.0, 14.0)
        Target := 45.0 * (K * 1.0) + Jitter
        Have := WheelAngle - 360.0 * (if (F := Floor[WheelAngle / 360.0]) then F * 1.0 else 0.0)
        Gap := Target - Have
        Delta := 360.0 * 5.0 + (if (Gap < 0.0) then Gap + 360.0 else Gap)
        Steps := 60
        Angles := for (I := 0..Steps, T := (I * 1.0) / (Steps * 1.0)) do Have + Delta * (1.0 - (1.0 - T) * (1.0 - T) * (1.0 - T))
        StepSecs := SpinSeconds / (Steps * 1.0)
        WheelSound.Play()
        if (WheelSign <> 0.0, C := WheelDisc.GetAnimationController[]):
            # pulls back a little first, then lets go
            Turns := for (I := 1..Steps, B := Angles[I], Was := if (I = 1) then Have - WheelWindUp else Angles[I - 1]) do WheelKey(B - Was, StepSecs)
            C.SetAnimation(array{WheelKey(-WheelWindUp, 0.35)} + Turns, ?Mode := animation_mode.OneShot)
            C.Play()
            Sleep(SpinSeconds + 0.4)
        else:
            Sleep(0.35)
            for (I := 1..Steps, A := Angles[I]) do WheelDisc.MoveTo(Pos, WheelAt(A), StepSecs)
        if (WheelDisc.TeleportTo[Pos, WheelAt(Have + Delta)]) {}   # exactly on the prize
        for (N := 0..2) do spawn{ SlapSplat(P, FromVector3(Pos + vector3{X := 110.0 * (N * 1.0 - 1.0), Y := -120.0, Z := 60.0}), ?Tint := MakeColorFromSRGB(1.0, 0.85, 0.2), ?Size := 1.6) }
        set WheelAngle = Have + Delta
        set WheelBusy = false
        if (set SpinPrize[P] = -1) {}
        GiveWedge(P, K)
        SavePlayer(P)
        if (SpinOpen[P]?, W := SpinScreens[P], Name := WheelNames[K]) then FillSpin(P, W, "You won {Name}")

    GiveWedge(P:player, K:int):void =
        if (K = 0) then AddBoost(P, 300.0, "Lucky Wheel")
        else if (K = 2) then AddBoost(P, 600.0, "Lucky Wheel")
        else if (K = 7) then AddBoost(P, 1800.0, "Lucky Wheel JACKPOT")
        else if (K = 3) then GiveLuck(P, 5, "Lucky Wheel")
        else if (K = 4) then Notify(P, RebirthNow(P, true))
        else if (K = 5) then AddFuseUses(P, 1)
        else if (K = 6) then FreeMutation(P)
        else if (L := LabOf[P], Lab := Labs[L], C := Cash[P]):
            Bag := Max(500.0, LabRate(Lab) * 180.0)
            if (set Cash[P] = C + Bag) then Notify(P, "Lucky Wheel: +${Short(Bag)} cash!")

    # ---------- rebirth stand ----------
    RebirthNeed(R:int)<transacts>:int = RebirthLuck + RebirthLuckStep * R

    OpenRebirth(A:agent):void =
        if (P := player[A], NoScreen[P], PUI := GetPlayerUI[P], set StandOpen[P] = true):
            W := if (Old := RebirthScreens[P]) then Old else WBP_Rebirth{}
            if (set RebirthScreens[P] = W) {}
            FillRebirth(P, W, "")
            PUI.AddWidget(W, player_ui_slot{InputMode := ui_input_mode.All})
            spawn{ RebirthLoop(P, W) }

    FillRebirth(P:player, W:WBP_Rebirth, Msg:string):void =
        R := if (X := Rebirths[P]) then X else 0
        Lk := if (X := Luck[P]) then X else 0
        Need := RebirthNeed(R)
        T := if (X := Tiers[P]) then X else 1
        NextT := Min(TierPush.Length, Max(T, R + 2))
        set W.RewardMulti = MakeMsg("x{OneDecimal(1.0 + 0.5 * ((R + 1) * 1.0), "")}")
        LockAdd := if (F := Floor[RebirthLockBonus]) then F else 10
        set W.RewardLock = MakeMsg("+{LockAdd} s")
        set W.RewardWeapon = MakeMsg(if (NextT > T) then "Tier {NextT}" else "Maxed")
        set W.LuckProgress = Min(1.0, (Lk * 1.0) / (Need * 1.0))
        set W.LuckReqText = MakeMsg("LUCK {Lk} / {Need}")
        set W.RebirthCount = MakeMsg("Rebirths: {R}")
        set W.VbuckRebirthShow = if (S := Store?, S.NoPrompts(P)?) then false else true
        set W.StatusText = MakeMsg(if (Msg <> "") then Msg else if (Lk >= Need) then "Ready to rebirth!" else "Buy luck at the Luck Lab to reach {Need}")

    RebirthLoop(P:player, W:WBP_Rebirth)<suspends>:void =
        var Open:logic = true
        loop:
            if (not Open?) then break
            Pick := race:
                block:
                    UntilGone(P)
                    0
                block:
                    W.RebirthBtnClick.Await()
                    1
                block:
                    W.VbuckRebirthBtnClick.Await()
                    2
                block:
                    W.CloseBtnClick.Await()
                    0
            if (Pick = 0) then set Open = false
            else if (Pick = 2, S := Store?, Row := S.Rows(3)[1]) then FillRebirth(P, W, S.Buy(P, Row))
            else FillRebirth(P, W, DoRebirth(P))
        if (PUI := GetPlayerUI[P]) then PUI.RemoveWidget(W)
        if (set StandOpen[P] = false) {}

    # Resets luck only; cash, monsters and the weapon stay. Gives more income, longer lock and a free weapon tier.
    DoRebirth(P:player):string = RebirthNow(P, false)

    # Free = Lucky Wheel prize or the 300 V-Bucks option: skips the Luck requirement.
    RebirthNow(P:player, Free:logic):string =
        R := if (X := Rebirths[P]) then X else 0
        Lk := if (X := Luck[P]) then X else 0
        Need := RebirthNeed(R)
        if (not Free?, Lk < Need):
            "Need {Need} luck (you have {Lk})"
        else if (set Rebirths[P] = R + 1, set Luck[P] = 0):
            T := if (X := Tiers[P]) then X else 1
            NextT := Min(TierPush.Length, Max(T, R + 2))
            if (NextT > T, set Tiers[P] = NextT) {}   # a stronger slap
            SavePlayer(P)
            Slapper := if (NextT > T, New := TierPush[NextT - 1], Row := ItemRows[Bank(HandOn, P)], New > Row.Push) then " + STRONGER SLAP" else ""
            Notify(P, "REBIRTH {R + 1}! Money x{OneDecimal(1.0 + 0.5 * ((R + 1) * 1.0), "")}{Slapper}")
            "Rebirth {R + 1} done! Luck is back to 0"
        else:
            ""

    # ---------- settings stand ----------
    OpenSettings(A:agent):void =
        if (P := player[A], NoScreen[P], PUI := GetPlayerUI[P], set StandOpen[P] = true):
            W := if (Old := SettingsScreens[P]) then Old else WBP_Settings{}
            if (set SettingsScreens[P] = W) {}
            FillSettings(P, W)
            PUI.AddWidget(W, player_ui_slot{InputMode := ui_input_mode.All})
            spawn{ SettingsLoop(P, W) }

    ToggleMusic(P:player):void =
        if (MusicOff[P]?):
            if (set MusicOff[P] = false) {}
            MusicPlayer.Play(P)
        else:
            if (set MusicOff[P] = true) {}
            MusicPlayer.Stop(P)
    # Play / Stop for one player only work on a device set to "Instigator Only" (Epic's notes in the digest), so ML2_AudioMusic is,
    # with its own auto-play off: it was silent in playtest 5.
    StartMusic(P:player)<suspends>:void =
        Sleep(2.0)   # the game has just loaded for this player
        if (P.IsActive[], not MusicOff[P]?):
            MusicPlayer.Play(P)
            Print("ML music: started for a player")
    ToggleSfx(P:player):void =
        Off := if (SfxOff[P]?) then false else true
        if (set SfxOff[P] = Off) {}
        for (D : StealAlarms + array{RareAlert, StealAlarm, SlapSound, ZapSound, CloakSound, WaveSound, EventSound, RumbleSound, ThunderSound, MeteorSound, WheelSound, BossRoar, MiniGrab, JarRattle, JarBurst} + RainSounds):
            if (Off?) then D.Register(P) else D.Unregister(P)

    # ---------- friends ----------
    # A friend = someone in your Fortnite party who is on this island. Verse can't read the friends list or open the invite menu.
    FriendOf(P:player, Q:player)<transacts>:logic = if (Q <> P, P.GetLocalParty().GetMemberMap()[Q]) then true else false

    # Let in by the friends switch: the locked door, the turret and the traps leave them alone, until they carry a monster.
    Welcome(Owner:player, Q:player)<transacts>:logic = if (FriendsIn[Owner]?, not Carrying[Q], FriendOf(Owner, Q)?) then true else false

    FriendPercent(P:player)<transacts>:int = Round[FriendBonus * (Bank(FriendsHere, P) * 1.0) * 100.0] or 0

    # Once a second, so it also catches people who party up or split up while playing.
    FriendTick():void =
        All := GetPlayspace().GetPlayers()
        for (P : All, L := LabOf[P]):
            Old := Bank(FriendsHere, P)
            var New:int = 0
            for (Q : All, FriendOf(P, Q)?) do set New += 1
            if (New <> Old, set FriendsHere[P] = New):
                RefreshDoor(L, P)
                if (T := JoinedAt[P], GetSimulationElapsedTime() - T > 10.0):   # just joined: don't cover the welcome back message
                    Notify(P, if (New > Old) then "A friend joined! +{FriendPercent(P)}% money while they're here" else "A friend left. Friend bonus: +{FriendPercent(P)}% money", ?Secs := 4.0)

    # The locked door ignores party friends while the switch is on. An open one has nobody to stop: LockLab calls this as it locks.
    RefreshDoor(L:int, P:player):void =
        if (Lab := Labs[L], Lab.Locked?):
            for (D : LabDoors(L), Q : GetPlayspace().GetPlayers(), Q <> P):
                if (Welcome(P, Q)?) then D.AddToIgnoreList(Q) else D.RemoveFromIgnoreList(Q)
    # Someone picked a monster up or lost it: that changes who a locked door lets through.
    RefreshDoors():void = for (P -> L : LabOf) do RefreshDoor(L, P)

    ToggleFriends(P:player):void =
        On := if (FriendsIn[P]?) then false else true
        if (set FriendsIn[P] = On, L := LabOf[P]) then RefreshDoor(L, P)

    InviteTip(P:player)<suspends>:void =
        Sleep(60.0)
        if (P.IsActive[], Bank(FriendsHere, P) = 0) then Notify(P, "Invite friends to your party: more money for each friend here!", ?Secs := 5.0)

    FillSettings(P:player, W:WBP_Settings, ?Sure:logic = false):void =
        set W.ResetText = MakeMsg(if (Sure?) then "YES, WIPE IT" else "RESTART")
        set W.ResetInfo = MakeMsg(if (Sure?) then "ARE YOU SURE? You will have nothing" else "Wipes your lab. You start over at $500")
        set W.MusicText = MakeMsg(if (MusicOff[P]?) then "OFF" else "ON")
        set W.SfxText = MakeMsg(if (SfxOff[P]?) then "OFF" else "ON")
        set W.FriendsText = MakeMsg(if (FriendsIn[P]?) then "ON" else "OFF")
        Fr := Bank(FriendsHere, P)
        set W.FriendsInfo = MakeMsg(if (Fr > 0) then "{Fr} party friend{if (Fr = 1) then "" else "s"} here: +{FriendPercent(P)}% money" else "Party up with friends for more money")
        Mins := if (T := JoinedAt[P], F := Floor[(GetSimulationElapsedTime() - T) / 60.0]) then F else 0
        R := if (X := Rebirths[P]) then X else 0
        St := if (X := Steals[P]) then X else 0
        Lk := if (X := Luck[P]) then X else 0
        Bst := if (B := BestRarity[P], Rr := Rarities[B]) then Rr.Name else "none yet"
        C := if (X := Cash[P]) then X else 0.0
        Rate := if (L := LabOf[P], Lab := Labs[L]) then LabRate(Lab) else 0.0
        Got := if (F := BookFound[P]) then (for (Cd : F, Cd < PageGoal) do Cd).Length else 0
        All := MonsterNames.Length * TitleLook() + LookSpecies(TitleLook()).Length * (Titles.Length - 1)
        set W.StatsText = MakeMsg("Playtime {Mins} min   Rebirths {R}   Luck {Lk}\nCash ${Short(C)}   Money/s ${Short(Rate)}   Steals {St}\nBook {Got}/{All}   Best: {Bst}\n{QuestLine(P)}")

    SettingsLoop(P:player, W:WBP_Settings)<suspends>:void =
        var Open:logic = true
        var Sure:logic = false
        loop:
            if (not Open?) then break
            Pick := race:
                block:
                    UntilGone(P)
                    0
                block:
                    W.CloseBtnClick.Await()
                    0
                block:
                    W.MusicBtnClick.Await()
                    3
                block:
                    W.SfxBtnClick.Await()
                    4
                block:
                    W.FriendsBtnClick.Await()
                    5
                block:
                    W.ResetBtnClick.Await()
                    6
                block:
                    Sleep(5.0)
                    2
            if (Pick = 0) then set Open = false
            else if (Pick = 6, Sure?):
                ResetLab(P)
                set Open = false
            else:
                if (Pick <> 2) then set Sure = (if (Pick = 6) then true else false)   # the first press only asks; any other button takes it back
                if (Pick = 3) then ToggleMusic(P)
                if (Pick = 4) then ToggleSfx(P)
                if (Pick = 5) then ToggleFriends(P)
                if (Pick >= 3) then SavePlayer(P)
                FillSettings(P, W, ?Sure := Sure)
        if (PUI := GetPlayerUI[P]) then PUI.RemoveWidget(W)
        if (set StandOpen[P] = false) {}

    # RESTART LAB (zaiyh 2026-12-25): everything earned in play goes back to a new player's start ($500). Kept: V-Bucks purchases and
    # credits (VIP, lab looks, paid levels, fusions, queued waves), the Monster Book and its bonuses, used codes, the login calendar,
    # daily quests, wheel timers, steals count and the settings switches.
    ResetLab(P:player):void =
        DropCarry(P)
        ClearTraps(P)
        if (L := LabOf[P], Lab := Labs[L]):
            for (K -> C : Carrying, C.FromLab = L) do CancelCarry(K, C)   # a thief mid-steal must not keep a wiped monster
            for (S -> Slot : Lab.Slots):
                Idx := L * ShelvesPerLab + S
                set Slot.Roll = false
                set Slot.Busy = false
                set Slot.Walking = false
                set Slot.WalkId += 1   # ends its walk or its jar opening
                set Slot.Level = 1
                if (Jar := ShelfJars[Idx]) then Jar.Hide()
                HideShelfTag(Idx)
                ClearShelfMon(Idx)
            set Lab.Pending = 0.0
        if (set Cash[P] = lab_save{}.Cash, set Rebirths[P] = 0, set Tiers[P] = 1, set Luck[P] = 0, set Boost[P] = 0.0, set BestRarity[P] = -1) {}
        if (set OwnedHands[P] = array{}, set Cloaks[P] = 0, set TrapStock[P] = 0, set HasSpeed[P] = false, set HasTurret[P] = false) {}
        UseHand(P, 0)
        SavePlayer(P)
        Notify(P, "LAB RESTARTED: you start over with ${Short(lab_save{}.Cash)}", ?Secs := 6.0)
        Print("ML reset: a player restarted their lab")

    # ---------- monster card: level up / sell ----------
    MaxLevel:int = 100
    LevelMult(Lv:int)<transacts>:float = 1.0 + 0.15 * ((Lv - 1) * 1.0)
    # Price of going from level Lv to Lv+1: a quarter of the monster's price, +12% per level.
    LevelCost(Roll:jar_roll, Lv:int):float =
        var C:float = JarCost(Roll) * 0.25
        for (I := 2..Lv) do set C *= 1.12
        C
    # Price of N levels from Lv (fewer if it hits MaxLevel), and how many that is.
    LevelsCost(Roll:jar_roll, Lv:int, N:int):tuple(float, int) =
        var Total:float = 0.0
        var Got:int = 0
        var C:float = LevelCost(Roll, Lv)   # carried from level to level: starting over for each one took 5,000 steps per card
        for (I := 0..N - 1, Lv + I < MaxLevel):
            set Total += C
            set Got += 1
            set C *= 1.12
        (Total, Got)
    SellValue(Roll:jar_roll, Lv:int):float = JarCost(Roll) * SellBack + LevelsCost(Roll, 1, Lv - 1)(0) * 0.5

    OpenCard(P:player, L:int, S:int):void =
        if (NoScreen[P], PUI := GetPlayerUI[P], set StandOpen[P] = true):
            W := if (Old := CardScreens[P]) then Old else WBP_MonsterCard{}
            if (set CardScreens[P] = W) {}
            FillCard(P, W, L, S, "")
            PUI.AddWidget(W, player_ui_slot{InputMode := ui_input_mode.All})
            spawn{ CardLoop(P, W, L, S) }

    FillCard(P:player, W:WBP_MonsterCard, L:int, S:int, Msg:string):void =
        if (Lab := Labs[L], Slot := Lab.Slots[S], Roll := Slot.Roll?):
            Lv := Slot.Level
            Base := JarIncome(Roll)
            Sp := SpeciesOf(Roll)
            set W.Pic0 = (if (Sp = 0) then true else false)
            set W.Pic1 = (if (Sp = 1) then true else false)
            set W.Pic2 = (if (Sp = 2) then true else false)
            set W.Pic3 = (if (Sp = 3) then true else false)
            set W.Pic4 = (if (Sp = 4) then true else false)
            set W.Pic5 = (if (Sp = 5) then true else false)
            set W.Pic6 = (if (Sp = 6) then true else false)
            set W.Pic7 = (if (Sp = 7) then true else false)
            set W.Pic8 = (if (Sp = 8) then true else false)
            set W.Pic9 = (if (Sp = 9) then true else false)
            set W.Pic10 = (if (Sp = 10) then true else false)
            set W.Pic11 = (if (Sp = 11) then true else false)
            set W.Pic12 = (if (Sp = 12) then true else false)
            set W.Pic13 = (if (Sp = 13) then true else false)
            set W.Pic14 = (if (Sp = 14) then true else false)
            set W.Pic15 = (if (Sp = 15) then true else false)
            set W.Pic16 = (if (Sp = 16) then true else false)
            set W.Pic17 = (if (Sp = 17) then true else false)
            set W.Pic18 = (if (Sp = 18) then true else false)
            set W.Pic19 = (if (Sp = 19) then true else false)
            set W.Pic20 = (if (Sp = 20) then true else false)
            set W.Pic21 = (if (Sp = 21) then true else false)
            set W.Pic22 = (if (Sp = 22) then true else false)
            set W.Pic23 = (if (Sp = 23) then true else false)
            set W.Pic24 = (if (Sp = 24) then true else false)
            set W.Pic25 = (if (Sp = 25) then true else false)
            set W.Pic26 = (if (Sp = 26) then true else false)
            set W.Pic27 = (if (Sp = 27) then true else false)
            set W.Pic28 = (if (Sp = 28) then true else false)
            set W.Pic29 = (if (Sp = 29) then true else false)
            set W.Pic30 = (if (Sp = 30) then true else false)
            set W.Pic31 = (if (Sp = 31) then true else false)
            set W.Pic32 = (if (Sp = 32) then true else false)
            set W.Pic33 = (if (Sp = 33) then true else false)
            set W.Pic34 = (if (Sp = 34) then true else false)
            set W.Pic35 = (if (Sp = 35) then true else false)
            set W.Pic36 = (if (Sp = 36) then true else false)
            set W.Pic37 = (if (Sp = 37) then true else false)
            set W.Pic38 = (if (Sp = 38) then true else false)
            set W.Pic39 = (if (Sp = 39) then true else false)
            set W.Pic40 = (if (Sp = 40) then true else false)
            set W.Pic41 = (if (Sp = 41) then true else false)
            set W.Pic42 = (if (Sp = 42) then true else false)
            set W.Pic43 = (if (Sp = 43) then true else false)
            set W.Pic44 = (if (Sp = 44) then true else false)
            set W.Pic45 = (if (Sp = 45) then true else false)
            set W.Pic46 = (if (Sp = 46) then true else false)
            set W.Pic47 = (if (Sp = 47) then true else false)
            set W.Pic48 = (if (Sp = 48) then true else false)
            set W.Pic49 = (if (Sp = 49) then true else false)
            set W.Pic50 = (if (Sp = 50) then true else false)
            set W.Pic51 = (if (Sp = 51) then true else false)
            set W.Pic52 = (if (Sp = 52) then true else false)
            set W.Pic53 = (if (Sp = 53) then true else false)
            set W.Pic54 = (if (Sp = 54) then true else false)
            set W.MonName = MakeMsg(JarLabel(Roll))
            set W.MonRarity = MakeMsg(if (R := Rarities[Roll.Rarity]) then R.Name else "")
            set W.Rar0 = (if (Roll.Rarity = 0) then true else false)
            set W.Rar1 = (if (Roll.Rarity = 1) then true else false)
            set W.Rar2 = (if (Roll.Rarity = 2) then true else false)
            set W.Rar3 = (if (Roll.Rarity = 3) then true else false)
            set W.Rar4 = (if (Roll.Rarity = 4) then true else false)
            set W.Rar5 = (if (Roll.Rarity = 5) then true else false)
            set W.Rar6 = (if (Roll.Rarity = 6) then true else false)
            set W.Rar7 = (if (Roll.Rarity = 7) then true else false)
            set W.Rar8 = (if (Roll.Rarity = 8) then true else false)
            set W.MonLevel = MakeMsg(if (Lv >= MaxLevel) then "LVL {Lv} MAX" else "LVL {Lv}")
            set W.MonIncome = MakeMsg(if (Lv >= MaxLevel) then "${Short(Base * LevelMult(Lv))}/s" else "${Short(Base * LevelMult(Lv))}/s  >  ${Short(Base * LevelMult(Lv + 1))}/s")
            set W.Up1Price = MakeMsg(PriceText(Roll, Lv, 1))
            set W.Up10Price = MakeMsg(PriceText(Roll, Lv, 10))
            set W.Up100Price = MakeMsg(PriceText(Roll, Lv, 100))
            set W.SellPrice = MakeMsg("SELL  +${Short(SellValue(Roll, Lv))}")
            set W.StatusText = MakeMsg(if (Msg <> "") then Msg else "+15% money per level")
        else:
            set W.StatusText = MakeMsg("This monster is gone!")

    PriceText(Roll:jar_roll, Lv:int, N:int):string =
        Cost := LevelsCost(Roll, Lv, N)
        if (Cost(1) = 0) then "MAX" else "${Short(Cost(0))}"

    CardLoop(P:player, W:WBP_MonsterCard, L:int, S:int)<suspends>:void =
        var Open:logic = true
        loop:
            if (not Open?) then break
            Pick := race:
                block:
                    UntilGone(P)
                    0
                block:
                    W.CloseBtnClick.Await()
                    0
                block:
                    W.Up1BtnClick.Await()
                    1
                block:
                    W.Up10BtnClick.Await()
                    10
                block:
                    W.Up100BtnClick.Await()
                    100
                block:
                    W.SellBtnClick.Await()
                    -1
            if (Pick = 0):
                set Open = false
            else if (Pick < 0):
                Msg := SellShelf(P, L, S)
                if (Msg = "") then set Open = false else FillCard(P, W, L, S, Msg)
            else:
                FillCard(P, W, L, S, LevelUp(P, L, S, Pick))
                RefreshShelfTag(L, S)
        if (PUI := GetPlayerUI[P]) then PUI.RemoveWidget(W)
        if (set StandOpen[P] = false) {}

    LevelUp(P:player, L:int, S:int, N:int):string =
        if (Lab := Labs[L], Slot := Lab.Slots[S], Roll := Slot.Roll?, not IsJar[Roll], not Slot.Busy?, C := Cash[P]):
            Lv := Slot.Level
            Cost := LevelsCost(Roll, Lv, N)
            Free := Bank(PaidLevels, P)
            if (Cost(1) = 0) then "Already max level!"
            else if (N = 1, Free > 0, set PaidLevels[P] = Free - 1):
                set Slot.Level = Lv + 1
                SavePlayer(P)
                "Level {Slot.Level}! ({Free - 1} bought levels left)"
            else if (C < Cost(0)) then "Need ${Short(Cost(0))}"
            else if (set Cash[P] = C - Cost(0)):
                set Slot.Level = Lv + Cost(1)
                SavePlayer(P)
                "Level {Slot.Level}!"
            else ""
        else "It's being stolen!"

    # "" = sold (the card closes).
    SellShelf(P:player, L:int, S:int):string =
        if (Lab := Labs[L], Slot := Lab.Slots[S], Roll := Slot.Roll?, not Slot.Busy?, C := Cash[P]):
            Back := SellValue(Roll, Slot.Level)
            Idx := L * ShelvesPerLab + S
            if (set Cash[P] = C + Back) {}
            set Slot.Roll = false
            set Slot.Level = 1
            set Slot.Walking = false
            set Slot.WalkId += 1
            if (Jar := ShelfJars[Idx]) then Jar.Hide()
            HideShelfTag(Idx)
            ClearShelfMon(Idx)
            Notify(P, "Sold {JarLabel(Roll)} for ${Short(Back)}")
            SavePlayer(P)
            ""
        else "It's being stolen!"

    # ---------- collection book ----------
    # Book pages ("looks"): 0 Normal, 1..12 the mutations, one page per trait (13 = Crowned ... 21 = Demon), then one per title
    # (22 = Destroyer ... 25 = Omnipotent), which only list the monsters that can carry a title.
    # Found codes: Species * 100 + Mutation; traits 1000000 + Species * 100 + Trait; titles 2000000 + Species * 100 + Title (saved in lab_save.Found).
    TitleLook()<transacts>:int = Mutations.Length + Traits.Length - 1
    BookLooks()<transacts>:int = TitleLook() + Titles.Length - 1
    LookCode(Sp:int, Look:int)<transacts>:int =
        if (Look < Mutations.Length) then Sp * 100 + Look
        else if (Look < TitleLook()) then 1000000 + Sp * 100 + (Look - Mutations.Length + 1)
        else 2000000 + Sp * 100 + (Look - TitleLook() + 1)
    LookName(Look:int):string =
        if (Look = 0) then "Normal"
        else if (M := Mutations[Look]) then M.Name
        else if (T := Traits[Look - Mutations.Length + 1]) then T.Name
        else if (T := Titles[Look - TitleLook() + 1]) then T.Name
        else "?"
    # The monsters on a page (indexes into MonsterNames), Commons first (like STB); a limited monster sits with its rarity.
    LookSpecies(Look:int)<transacts>:[]int =
        From := if (Look < TitleLook()) then 0 else TitleFrom
        for (Rar -> R : Rarities, Rar >= From, Sp : (if (Rar = GuestRarity) then R.Pool + EventOnly else R.Pool)) do Sp
    # The page on tab Slot of a list page: 6 tabs each, the titles have the last list page to themselves. -1 = no tab there.
    BookLists()<transacts>:int = (Quotient[TitleLook() + 5, 6] or 1) + 1
    TabLook(List:int, Slot:int)<transacts>:int =
        if (List = BookLists() - 1) then TitleLook() + Slot
        else if (List * 6 + Slot < TitleLook()) then List * 6 + Slot
        else -1

    LogFound(P:player, Roll:jar_roll):void =
        if (Roll.Trait > 0) then LogOn(P, Roll, Mutations.Length + Roll.Trait - 1)
        if (Roll.Title > 0) then LogOn(P, Roll, TitleLook() + Roll.Title - 1)
        LogOn(P, Roll, Roll.Mutation)

    # Only this page and this rarity can have become complete, so only they are counted.
    LogOn(P:player, Roll:jar_roll, Page:int):void =
        Sp := SpeciesOf(Roll)
        Code := LookCode(Sp, Page)
        Have := if (F := BookFound[P]) then F else array{}
        if (not Have.Find[Code]):
            if (set BookFound[P] = Have + array{Code}) {}
            Notify(P, "NEW in your Monster Book: {JarLabel(Roll)}!")
            for (Rar -> R : Rarities, Page = 0, R.Pool.Find[Sp], Bonus := RarityBonus[Rar], not HasGoal(P, RarityGoal + Rar)?, RarityFound(P, Rar) >= R.Pool.Length):
                AddGoal(P, RarityGoal + Rar)
                spawn{ QuestNote(P, "EVERY {R.Name} MONSTER FOUND! +{Bonus}% money forever", false) }
            if (not HasGoal(P, PageGoal + Page)?, PageFound(P, Page) >= PageSize(Page)):
                AddGoal(P, PageGoal + Page)
                spawn{ QuestNote(P, "BOOK PAGE COMPLETE! +10% money forever", false) }

    # A finished goal is saved in Found as well, so a monster added in a later update never takes a "forever" bonus away.
    PageGoal:int = 3000000     # + page
    RarityGoal:int = 4000000   # + rarity: every monster of it found on the Normal page
    RarityBonus:[]int = array{5, 5, 5, 10, 10, 15, 15, 20, 25}   # % money, same order as Rarities (first try, tune in playtests)
    HasGoal(P:player, Goal:int)<transacts>:logic = if (F := BookFound[P], F.Find[Goal]) then true else false
    RarityFound(P:player, Rar:int)<transacts>:int =
        Have := if (F := BookFound[P]) then F else array{}
        if (R := Rarities[Rar]) then (for (Sp : R.Pool, Have.Find[Sp * 100]) do Sp).Length else 0
    AddGoal(P:player, Goal:int):void =
        Have := if (F := BookFound[P]) then F else array{}
        if (set BookFound[P] = Have + array{Goal}) {}
        SumGoals(P)
    SumGoals(P:player):void =
        var Bonus:int = 0
        for (Page := 0..BookLooks() - 1, HasGoal(P, PageGoal + Page)?) do set Bonus += 10
        for (Rar -> B : RarityBonus, HasGoal(P, RarityGoal + Rar)?) do set Bonus += B
        if (set BookPct[P] = Bonus) {}
    BookMult(P:player):float = 1.0 + Bank(BookPct, P) * 0.01
    # A save from before goals were stored gets the ones it had already reached.
    LoadGoals(P:player):void =
        for (Page := 0..BookLooks() - 1, not HasGoal(P, PageGoal + Page)?, PageFound(P, Page) >= PageSize(Page)) do AddGoal(P, PageGoal + Page)
        for (Rar -> R : Rarities, not HasGoal(P, RarityGoal + Rar)?, RarityFound(P, Rar) >= R.Pool.Length) do AddGoal(P, RarityGoal + Rar)
        SumGoals(P)
    GoalLine(P:player, Rar:int):string =
        if (R := Rarities[Rar], B := RarityBonus[Rar]):
            "{if (HasGoal(P, RarityGoal + Rar)?) then "DONE" else "{RarityFound(P, Rar)}/{R.Pool.Length}"}   +{B}%"
        else ""
    # The card's edge: its monster's rarity (a limited monster is in no pool).
    RarFrame(Sp:int)<transacts>:?texture =
        Hits := for (Rar -> R : Rarities, R.Pool.Find[Sp]) do Rar
        if (T := RarFrames[if (H := Hits[0]) then H else GuestRarity]) then option{T} else false

    PageFound(P:player, Page:int)<transacts>:int =
        Have := if (F := BookFound[P]) then F else array{}
        First := LookCode(0, Page)
        var N:int = 0
        for (Sp : LookSpecies(Page), Have.Find[First + Sp * 100], not EventOnly.Find[Sp]) do set N += 1
        N
    # How many a page needs: limited monsters are on it but don't count.
    PageSize(Page:int)<transacts>:int =
        Need := for (Sp : LookSpecies(Page), not EventOnly.Find[Sp]) do Sp
        Need.Length

    OpenBook(A:agent):void =
        if (P := player[A], NoScreen[P], PUI := GetPlayerUI[P], set StandOpen[P] = true):
            # Card art until the real Book pictures are in (the portrait HypeHUD baked for the design).
            DefaultPic := HypeHUD._Shared.Textures.T_HH_17b7edb1d3ced0c1
            W := if (Old := BookScreens[P]) then Old else WBP_Collection{Pic0 := DefaultPic, Pic1 := DefaultPic, Pic2 := DefaultPic, Pic3 := DefaultPic, Pic4 := DefaultPic, Pic5 := DefaultPic, Pic6 := DefaultPic, Pic7 := DefaultPic, Pic8 := DefaultPic, Pic9 := DefaultPic, Pic10 := DefaultPic, Pic11 := DefaultPic, Pic12 := DefaultPic, Pic13 := DefaultPic, Pic14 := DefaultPic, Pic15 := DefaultPic, Pic16 := DefaultPic, Pic17 := DefaultPic, Pic18 := DefaultPic, Pic19 := DefaultPic, Pic20 := DefaultPic, Pic21 := DefaultPic, Pic22 := DefaultPic, Pic23 := DefaultPic, Frame0 := DefaultPic, Frame1 := DefaultPic, Frame2 := DefaultPic, Frame3 := DefaultPic, Frame4 := DefaultPic, Frame5 := DefaultPic, Frame6 := DefaultPic, Frame7 := DefaultPic, Frame8 := DefaultPic, Frame9 := DefaultPic, Frame10 := DefaultPic, Frame11 := DefaultPic, Frame12 := DefaultPic, Frame13 := DefaultPic, Frame14 := DefaultPic, Frame15 := DefaultPic, Frame16 := DefaultPic, Frame17 := DefaultPic, Frame18 := DefaultPic, Frame19 := DefaultPic, Frame20 := DefaultPic, Frame21 := DefaultPic, Frame22 := DefaultPic, Frame23 := DefaultPic}
            if (set BookScreens[P] = W) {}
            FillBook(P, W)
            PUI.AddWidget(W, player_ui_slot{InputMode := ui_input_mode.All})
            spawn{ BookLoop(P, W) }

    # 24 cards per sub-page: sub-page 0 = monsters 0-23, sub-page 1 = 24 and up.
    FillBook(P:player, W:WBP_Collection):void =
        Page := if (B := BookPage[P]) then B else 0
        Sub := if (B := BookSub[P]) then B else 0
        Have := if (F := BookFound[P]) then F else array{}
        List0 := LookSpecies(Page)
        Subs := Quotient[List0.Length + 23, 24] or 1
        PicLook := if (Page < TitleLook()) then Page else 0   # a title doesn't change the model: Normal picture
        Cards := for (K := 0..23):
            if (Sp := List0[Sub * 24 + K], Nm := MonsterNames[Sp]):
                Got := logic{Have.Find[LookCode(Sp, Page)]}
                (true, (if (Got?) then false else true), Nm, BookPic(Sp, PicLook), RarFrame(Sp))
            else:
                (false, true, "", BookPic(-1, 0), RarFrame(-1))
        if (C := Cards[0]):
            set W.Card0Show = C(0)
            set W.Lock0 = C(1)
            set W.Name0 = MakeMsg(C(2))
            if (Pic := C(3)?) then set W.Pic0 = Pic
            if (Fr := C(4)?) then set W.Frame0 = Fr
        if (C := Cards[1]):
            set W.Card1Show = C(0)
            set W.Lock1 = C(1)
            set W.Name1 = MakeMsg(C(2))
            if (Pic := C(3)?) then set W.Pic1 = Pic
            if (Fr := C(4)?) then set W.Frame1 = Fr
        if (C := Cards[2]):
            set W.Card2Show = C(0)
            set W.Lock2 = C(1)
            set W.Name2 = MakeMsg(C(2))
            if (Pic := C(3)?) then set W.Pic2 = Pic
            if (Fr := C(4)?) then set W.Frame2 = Fr
        if (C := Cards[3]):
            set W.Card3Show = C(0)
            set W.Lock3 = C(1)
            set W.Name3 = MakeMsg(C(2))
            if (Pic := C(3)?) then set W.Pic3 = Pic
            if (Fr := C(4)?) then set W.Frame3 = Fr
        if (C := Cards[4]):
            set W.Card4Show = C(0)
            set W.Lock4 = C(1)
            set W.Name4 = MakeMsg(C(2))
            if (Pic := C(3)?) then set W.Pic4 = Pic
            if (Fr := C(4)?) then set W.Frame4 = Fr
        if (C := Cards[5]):
            set W.Card5Show = C(0)
            set W.Lock5 = C(1)
            set W.Name5 = MakeMsg(C(2))
            if (Pic := C(3)?) then set W.Pic5 = Pic
            if (Fr := C(4)?) then set W.Frame5 = Fr
        if (C := Cards[6]):
            set W.Card6Show = C(0)
            set W.Lock6 = C(1)
            set W.Name6 = MakeMsg(C(2))
            if (Pic := C(3)?) then set W.Pic6 = Pic
            if (Fr := C(4)?) then set W.Frame6 = Fr
        if (C := Cards[7]):
            set W.Card7Show = C(0)
            set W.Lock7 = C(1)
            set W.Name7 = MakeMsg(C(2))
            if (Pic := C(3)?) then set W.Pic7 = Pic
            if (Fr := C(4)?) then set W.Frame7 = Fr
        if (C := Cards[8]):
            set W.Card8Show = C(0)
            set W.Lock8 = C(1)
            set W.Name8 = MakeMsg(C(2))
            if (Pic := C(3)?) then set W.Pic8 = Pic
            if (Fr := C(4)?) then set W.Frame8 = Fr
        if (C := Cards[9]):
            set W.Card9Show = C(0)
            set W.Lock9 = C(1)
            set W.Name9 = MakeMsg(C(2))
            if (Pic := C(3)?) then set W.Pic9 = Pic
            if (Fr := C(4)?) then set W.Frame9 = Fr
        if (C := Cards[10]):
            set W.Card10Show = C(0)
            set W.Lock10 = C(1)
            set W.Name10 = MakeMsg(C(2))
            if (Pic := C(3)?) then set W.Pic10 = Pic
            if (Fr := C(4)?) then set W.Frame10 = Fr
        if (C := Cards[11]):
            set W.Card11Show = C(0)
            set W.Lock11 = C(1)
            set W.Name11 = MakeMsg(C(2))
            if (Pic := C(3)?) then set W.Pic11 = Pic
            if (Fr := C(4)?) then set W.Frame11 = Fr
        if (C := Cards[12]):
            set W.Card12Show = C(0)
            set W.Lock12 = C(1)
            set W.Name12 = MakeMsg(C(2))
            if (Pic := C(3)?) then set W.Pic12 = Pic
            if (Fr := C(4)?) then set W.Frame12 = Fr
        if (C := Cards[13]):
            set W.Card13Show = C(0)
            set W.Lock13 = C(1)
            set W.Name13 = MakeMsg(C(2))
            if (Pic := C(3)?) then set W.Pic13 = Pic
            if (Fr := C(4)?) then set W.Frame13 = Fr
        if (C := Cards[14]):
            set W.Card14Show = C(0)
            set W.Lock14 = C(1)
            set W.Name14 = MakeMsg(C(2))
            if (Pic := C(3)?) then set W.Pic14 = Pic
            if (Fr := C(4)?) then set W.Frame14 = Fr
        if (C := Cards[15]):
            set W.Card15Show = C(0)
            set W.Lock15 = C(1)
            set W.Name15 = MakeMsg(C(2))
            if (Pic := C(3)?) then set W.Pic15 = Pic
            if (Fr := C(4)?) then set W.Frame15 = Fr
        if (C := Cards[16]):
            set W.Card16Show = C(0)
            set W.Lock16 = C(1)
            set W.Name16 = MakeMsg(C(2))
            if (Pic := C(3)?) then set W.Pic16 = Pic
            if (Fr := C(4)?) then set W.Frame16 = Fr
        if (C := Cards[17]):
            set W.Card17Show = C(0)
            set W.Lock17 = C(1)
            set W.Name17 = MakeMsg(C(2))
            if (Pic := C(3)?) then set W.Pic17 = Pic
            if (Fr := C(4)?) then set W.Frame17 = Fr
        if (C := Cards[18]):
            set W.Card18Show = C(0)
            set W.Lock18 = C(1)
            set W.Name18 = MakeMsg(C(2))
            if (Pic := C(3)?) then set W.Pic18 = Pic
            if (Fr := C(4)?) then set W.Frame18 = Fr
        if (C := Cards[19]):
            set W.Card19Show = C(0)
            set W.Lock19 = C(1)
            set W.Name19 = MakeMsg(C(2))
            if (Pic := C(3)?) then set W.Pic19 = Pic
            if (Fr := C(4)?) then set W.Frame19 = Fr
        if (C := Cards[20]):
            set W.Card20Show = C(0)
            set W.Lock20 = C(1)
            set W.Name20 = MakeMsg(C(2))
            if (Pic := C(3)?) then set W.Pic20 = Pic
            if (Fr := C(4)?) then set W.Frame20 = Fr
        if (C := Cards[21]):
            set W.Card21Show = C(0)
            set W.Lock21 = C(1)
            set W.Name21 = MakeMsg(C(2))
            if (Pic := C(3)?) then set W.Pic21 = Pic
            if (Fr := C(4)?) then set W.Frame21 = Fr
        if (C := Cards[22]):
            set W.Card22Show = C(0)
            set W.Lock22 = C(1)
            set W.Name22 = MakeMsg(C(2))
            if (Pic := C(3)?) then set W.Pic22 = Pic
            if (Fr := C(4)?) then set W.Frame22 = Fr
        if (C := Cards[23]):
            set W.Card23Show = C(0)
            set W.Lock23 = C(1)
            set W.Name23 = MakeMsg(C(2))
            if (Pic := C(3)?) then set W.Pic23 = Pic
            if (Fr := C(4)?) then set W.Frame23 = Fr
        N := PageFound(P, Page)
        Total := PageSize(Page)
        set W.PageTitle = MakeMsg(LookName(Page))
        set W.SubPageText = MakeMsg("{Sub + 1} / {Subs}")
        # Left column: 5 list pages of up to 6 tabs; the yellow outline sits on the open variant if it's on this list page.
        List := if (B := BookList[P]) then B else 0
        set W.ListPage0On = logic{List = 0}
        set W.ListPage1On = logic{List = 1}
        set W.ListPage2On = logic{List = 2}
        set W.ListPage3On = logic{List = 3}
        set W.ListPage4On = logic{List = 4}
        set W.ListPageText = MakeMsg("{if (List = BookLists() - 1) then "Titles" else "Variants"}   {List + 1} / {BookLists()}")
        set W.Sel0On = logic{Page = TabLook(List, 0)}
        set W.Sel1On = logic{Page = TabLook(List, 1)}
        set W.Sel2On = logic{Page = TabLook(List, 2)}
        set W.Sel3On = logic{Page = TabLook(List, 3)}
        set W.Sel4On = logic{Page = TabLook(List, 4)}
        set W.Sel5On = logic{Page = TabLook(List, 5)}
        set W.PageCount = MakeMsg("{N} / {Total}")
        set W.PageProgress = (N * 1.0) / (Total * 1.0)
        set W.RewardText = MakeMsg(if (HasGoal(P, PageGoal + Page)?) then "PAGE COMPLETE!\n+10% money forever" else "Complete this page:\n+10% money forever")
        set W.GoalsShow = logic{Page = 0}   # the rarity goals count Normal monsters, so they show on that page
        set W.Goal0 = MakeMsg(GoalLine(P, 0))
        set W.Goal1 = MakeMsg(GoalLine(P, 1))
        set W.Goal2 = MakeMsg(GoalLine(P, 2))
        set W.Goal3 = MakeMsg(GoalLine(P, 3))
        set W.Goal4 = MakeMsg(GoalLine(P, 4))
        set W.Goal5 = MakeMsg(GoalLine(P, 5))
        set W.Goal6 = MakeMsg(GoalLine(P, 6))
        set W.Goal7 = MakeMsg(GoalLine(P, 7))
        set W.Goal8 = MakeMsg(GoalLine(P, 8))
        set W.StatusText = MakeMsg("Page {Page + 1} of {BookLooks()}\nBook bonus: +{Bank(BookPct, P)}% money")

    BookLoop(P:player, W:WBP_Collection)<suspends>:void =
        var Open:logic = true
        var ToLooks:logic = false
        loop:
            if (not Open?) then break
            Pick := race:
                block:
                    UntilGone(P)
                    0
                block:
                    W.CloseBtnClick.Await()
                    0
                block:
                    W.PrevBtnClick.Await()
                    -1
                block:
                    W.NextBtnClick.Await()
                    1
                block:
                    W.SubPrevBtnClick.Await()
                    -2
                block:
                    W.SubNextBtnClick.Await()
                    2
                block:
                    W.LooksBtnClick.Await()
                    300
                block:
                    W.Var0BtnClick.Await()
                    100
                block:
                    W.Var1BtnClick.Await()
                    101
                block:
                    W.Var2BtnClick.Await()
                    102
                block:
                    W.Var3BtnClick.Await()
                    103
                block:
                    W.Var4BtnClick.Await()
                    104
                block:
                    W.Var5BtnClick.Await()
                    105
                block:
                    W.Var6BtnClick.Await()
                    106
                block:
                    W.Var7BtnClick.Await()
                    107
                block:
                    W.Var8BtnClick.Await()
                    108
                block:
                    W.Var9BtnClick.Await()
                    109
                block:
                    W.Var10BtnClick.Await()
                    110
                block:
                    W.Var11BtnClick.Await()
                    111
                block:
                    W.Var12BtnClick.Await()
                    112
                block:
                    W.Var13BtnClick.Await()
                    113
                block:
                    W.Var14BtnClick.Await()
                    114
                block:
                    W.Var15BtnClick.Await()
                    115
                block:
                    W.Var16BtnClick.Await()
                    116
                block:
                    W.Var17BtnClick.Await()
                    117
                block:
                    W.Var18BtnClick.Await()
                    118
                block:
                    W.Var19BtnClick.Await()
                    119
                block:
                    W.Var20BtnClick.Await()
                    120
                block:
                    W.Var21BtnClick.Await()
                    121
                block:
                    W.Var22BtnClick.Await()
                    122
                block:
                    W.Var23BtnClick.Await()
                    123
                block:
                    W.Var24BtnClick.Await()
                    124
                block:
                    W.Var25BtnClick.Await()
                    125
            if (Pick = 0 or Pick = 300):
                set Open = false
                set ToLooks = logic{Pick = 300}
            else if (Pick = -2 or Pick = 2):
                Sub := if (B := BookSub[P]) then B else 0
                Subs := Quotient[LookSpecies(if (B := BookPage[P]) then B else 0).Length + 23, 24] or 1
                Step := if (Pick > 0) then 1 else -1
                if (Next := Mod[Sub + Step + Subs, Subs], set BookSub[P] = Next) {}
                FillBook(P, W)
            else if (Pick >= 100):   # a variant tab on the left
                if (set BookPage[P] = Pick - 100, set BookSub[P] = 0) {}
                FillBook(P, W)
            else:   # PREV / NEXT flip the variant list, 6 tabs per list page (like STB)
                List := if (B := BookList[P]) then B else 0
                Lists := BookLists()
                if (Next := Mod[List + Pick + Lists, Lists], set BookList[P] = Next) {}
                FillBook(P, W)
        if (PUI := GetPlayerUI[P]) then PUI.RemoveWidget(W)
        if (set StandOpen[P] = false) {}
        if (ToLooks?) then OpenLooks(P)

    # ---------- Lab Looks screen (opened from the Monster Book, like STB's Bases menu) ----------
    # Cards left to right: Plain, Toxic (free) | Spiral, Blood Moon, Dragon Forge (800 V-Bucks each). Value = look index.
    LookCards:[]int = array{0, 4, 1, 2, 3}

    OpenLooks(P:player):void =
        if (NoScreen[P], PUI := GetPlayerUI[P], set StandOpen[P] = true):
            W := if (Old := LookScreens[P]) then Old else WBP_LabLooks{}
            if (set LookScreens[P] = W) {}
            FillLooks(P, W, "")
            PUI.AddWidget(W, player_ui_slot{InputMode := ui_input_mode.All})
            spawn{ LooksLoop(P, W) }

    LookInfo(P:player, K:int):string =
        if (Bank(LookOf, P) = K) then "In use"
        else if (OwnsLook(P, K)?) then "Owned. Press SELECT to use it"
        else if (K = 4) then "Finish the Toxic page of the Monster Book ({PageFound(P, 2)} / {PageSize(2)})"
        else "800 V-Bucks. Yours forever"

    FillLooks(P:player, W:WBP_LabLooks, Msg:string):void =
        Cur := Bank(LookOf, P)
        set W.Look0Info = MakeMsg(LookInfo(P, 0))
        set W.Look1Info = MakeMsg(LookInfo(P, 4))
        set W.Look2Info = MakeMsg(LookInfo(P, 1))
        set W.Look3Info = MakeMsg(LookInfo(P, 2))
        set W.Look4Info = MakeMsg(LookInfo(P, 3))
        set W.Look0On = logic{Cur = 0}
        set W.Look1On = logic{Cur = 4}
        set W.Look2On = logic{Cur = 1}
        set W.Look3On = logic{Cur = 2}
        set W.Look4On = logic{Cur = 3}
        set W.StatusText = MakeMsg(if (Msg <> "") then Msg else "Your lab look is what everyone sees at your lab. Premium looks are yours forever.")

    LooksLoop(P:player, W:WBP_LabLooks)<suspends>:void =
        var Open:logic = true
        loop:
            if (not Open?) then break
            Pick := race:
                block:
                    UntilGone(P)
                    -1
                block:
                    W.CloseBtnClick.Await()
                    -1
                block:
                    W.Look0BtnClick.Await()
                    0
                block:
                    W.Look1BtnClick.Await()
                    1
                block:
                    W.Look2BtnClick.Await()
                    2
                block:
                    W.Look3BtnClick.Await()
                    3
                block:
                    W.Look4BtnClick.Await()
                    4
            if (Pick < 0):
                set Open = false
            else if (K := LookCards[Pick]):
                if (OwnsLook(P, K)?):
                    UseLook(P, K)
                    Nm := LookNames[K] or ""
                    FillLooks(P, W, "Lab look: {Nm}")
                else if (K = 4):
                    FillLooks(P, W, "Finish every monster on the Toxic page of the Monster Book to unlock the Toxic Lab")
                else if (S := Store?, S.NoPrompts(P)?):
                    FillLooks(P, W, "Premium looks are in the Lab Store")
                else if (S := Store?, Row := S.Rows(1)[K - 1]):
                    # The player pressed SELECT on a look they don't own: that's their own choice to open the purchase.
                    FillLooks(P, W, S.Buy(P, Row))
        if (PUI := GetPlayerUI[P]) then PUI.RemoveWidget(W)
        if (set StandOpen[P] = false) {}


    # ---------- mutation waves ----------
    MutName(M:int):string = if (X := Mutations[M], X.Name <> "") then X.Name else "Normal"

    MinSec(Secs:float)<transacts>:string =
        T := if (I := Floor[Secs]) then Max(0, I) else 0
        Sec := Mod[T, 60] or 0
        Pad := if (Sec < 10) then "0" else ""
        "{Quotient[T, 60] or 0}:{Pad}{Sec}"

    OpenWaves(A:agent):void =
        if (P := player[A], NoScreen[P], PUI := GetPlayerUI[P], set StandOpen[P] = true):
            W := if (Old := WaveScreens[P]) then Old else WBP_WaveShop{}
            if (set WaveScreens[P] = W) {}
            FillWaves(P, W, "")
            PUI.AddWidget(W, player_ui_slot{InputMode := ui_input_mode.All})
            spawn{ WaveLoop(P, W) }

    FillWaves(P:player, W:WBP_WaveShop, Msg:string):void =
        Mins := Floor[WaveMinutes] or 5
        Prices := array{150, 200, 400}
        Infos := for (M : WaveChoices) do "{MutName(M)} chance {Pct(MutChance(M, BeltFeatured(), BeltMutBoost()))} -> {Pct(MutChance(M, array{M, CurEvent().Featured}, Max(CurEvent().MutBoost, 3.0)))}, {Mins} min"
        set W.Wave0Name = MakeMsg(WaveNames[0] or "")
        set W.Wave1Name = MakeMsg(WaveNames[1] or "")
        set W.Wave2Name = MakeMsg(WaveNames[2] or "")
        set W.Wave0Info = MakeMsg(Infos[0] or "")
        set W.Wave1Info = MakeMsg(Infos[1] or "")
        set W.Wave2Info = MakeMsg(Infos[2] or "")
        set W.Wave0Price = MakeMsg("{Prices[0] or 150} V-Bucks")
        set W.Wave1Price = MakeMsg("{Prices[1] or 200} V-Bucks")
        set W.Wave2Price = MakeMsg("{Prices[2] or 400} V-Bucks")
        Now := GetSimulationElapsedTime()
        set W.RefreshText = MakeMsg(if (WaveQueue.Length > 0) then "{WaveQueue.Length} wave(s) queued" else "")
        set W.ActiveText = MakeMsg(if (WaveMut >= 0, Now < WaveEnds) then "Active: {MutName(WaveMut)} wave {MinSec(WaveEnds - Now)}" else "No wave running")
        set W.StatusText = MakeMsg(if (Msg <> "") then Msg else "{WaveGiftCount} Legendaries guaranteed. For everyone. Chances are per belt monster")

    WaveLoop(P:player, W:WBP_WaveShop)<suspends>:void =
        var Open:logic = true
        var Msg:string = ""
        loop:
            if (not Open?) then break
            Pick := race:
                block:
                    UntilGone(P)
                    -1
                block:
                    W.CloseBtnClick.Await()
                    -1
                block:
                    W.Buy0BtnClick.Await()
                    0
                block:
                    W.Buy1BtnClick.Await()
                    1
                block:
                    W.Buy2BtnClick.Await()
                    2
                block:
                    Sleep(1.0)
                    9
            if (Pick < 0) then set Open = false
            else if (Pick < 3, S := Store?, Row := S.Rows(4)[Pick]) then set Msg = S.Buy(P, Row)
            FillWaves(P, W, Msg)
        if (PUI := GetPlayerUI[P]) then PUI.RemoveWidget(W)
        if (set StandOpen[P] = false) {}

    # A bought wave starts now, or right after the running one (WaveTick in IncomeLoop).
    QueueWave(P:player, M:int):void =
        Now := GetSimulationElapsedTime()
        if (WaveMut >= 0, Now < WaveEnds):
            set WaveQueue += array{queued_wave{Who := P, M := M}}
            Notify(P, "Your {MutName(M)} wave starts when the current wave ends")
            SavePlayer(P)
        else:
            StartWave(M)

    StartWave(M:int):void =
        set WaveMut = M
        set WaveEnds = GetSimulationElapsedTime() + WaveMinutes * 60.0
        WaveSound.Play()
        BigWave(WaveLook(M), ?Paid := true)
        spawn{ WaveGifts(M) }
        for (Q : GetPlayspace().GetPlayers()) do Notify(Q, "{MutName(M)} WAVE for {Floor[WaveMinutes] or 5} min! {WaveGiftCount} Legendary {MutName(M)} monsters are coming", ?Secs := 5.0)

    # A bought wave is better than an event's own (zaiyh, playtest 5): it always brings this many Legendaries of its kind, spread over
    # the wave. A fixed number, shown in the shop, never a paid chance.
    WaveGiftCount:int = 2
    WaveGifts(M:int)<suspends>:void =
        for (N := 1..WaveGiftCount):
            Sleep(8.0)
            set LastRare = -100.0   # a paid Legendary always gets its alert
            spawn{ ForceBelt(4, ?Mut := M) }
            Sleep(WaveMinutes * 60.0 / (WaveGiftCount * 1.0) - 10.0)

    WaveTick():void =
        if (WaveQueue.Length > 0, not WaveOn()?, Next := WaveQueue[0]):
            set WaveQueue = WaveQueue.Slice[1] or array{}
            StartWave(Next.M)
            SavePlayer(Next.Who)   # no longer queued in their save

    # ---------- fusion machine ----------
    # Feed 3 monsters of one tier (Rare and up; below Mythic only with free fusions). Odds: same tier 60%, next tier 30%, next tier + mutation 10%.
    FuseTiers:[]int = array{2, 3, 4, 5, 6, 7}

    # The screen opens on the best tier you can fuse right now, else the one you have most of.
    BestFuseTier(P:player):int =
        var Best:int = 0
        var Most:int = 0
        for (I -> T : FuseTiers):
            N := Min(3, FuseCandidates(P, T).Length)
            if (N > 0, N >= Most):
                set Best = I
                set Most = N
        Best

    # Your home monsters of rarity T, weakest first (the ones a fuse eats).
    FuseCandidates(P:player, T:int):[]int =
        var Left:[]int = array{}
        if (L := LabOf[P], Lab := Labs[L]):
            for (S -> Slot : Lab.Slots, Roll := Slot.Roll?, Roll.Rarity = T, not IsJar[Roll], not Slot.Busy?, not Slot.Walking?) do set Left += array{S}
            var Sorted:[]int = array{}
            for (Pass := 0..Left.Length - 1):
                var Best:int = -1
                var BestInc:float = 0.0
                for (S : Left, not Sorted.Find[S], Slot := Lab.Slots[S], Roll := Slot.Roll?, Inc := JarIncome(Roll) * LevelMult(Slot.Level), Best < 0 or Inc < BestInc):
                    set Best = S
                    set BestInc = Inc
                if (Best >= 0) then set Sorted += array{Best}
            set Left = Sorted
        Left

    TierName(T:int):string = if (R := Rarities[T]) then R.Name else "?"

    OpenFuse(A:agent):void =
        if (P := player[A], NoScreen[P], PUI := GetPlayerUI[P], set StandOpen[P] = true):
            W := if (Old := FuseScreens[P]) then Old else WBP_FuseMachine{}
            Best := BestFuseTier(P)
            if (set FuseScreens[P] = W, set FuseTier[P] = Best) {}
            FillFuse(P, W, "")
            PUI.AddWidget(W, player_ui_slot{InputMode := ui_input_mode.All})
            spawn{ FuseLoop(P, W) }

    FillFuse(P:player, W:WBP_FuseMachine, Msg:string):void =
        Ti := if (X := FuseTier[P]) then X else 0
        T := if (X := FuseTiers[Ti]) then X else 5
        Next := Min(T + 1, Rarities.Length - 1)
        Have := FuseCandidates(P, T)
        Names := for (I := 0..2) do (if (S := Have[I], L := LabOf[P], Lab := Labs[L], Slot := Lab.Slots[S], Roll := Slot.Roll?) then "{JarLabel(Roll)}\nLVL {Slot.Level}" else "EMPTY")
        if (X := Names[0]) then set W.Slot0Text = MakeMsg(X)
        if (X := Names[1]) then set W.Slot1Text = MakeMsg(X)
        if (X := Names[2]) then set W.Slot2Text = MakeMsg(X)
        set W.TierText = MakeMsg("{TierName(T)}: {Min(3, Have.Length)} of 3")
        set W.Out0Text = MakeMsg("New {TierName(T)}\n60%")
        set W.Out1Text = MakeMsg("{TierName(Next)}!\n30%")
        set W.Out2Text = MakeMsg("Mutated {TierName(Next)}!\n10%")
        set W.OddsText = MakeMsg(FusionOddsText())
        set W.FuseCostText = MakeMsg(if (T >= 5) then "200 V-Bucks per fusion  |  Free fusions: {Bank(FuseUses, P)}" else "Free fusions: {Bank(FuseUses, P)}  (from the Lucky Wheel)")
        set W.FuseInfo = MakeMsg("Keep 3 {TierName(T)} monsters in your lab, then press FUSE: 3 go in, 1 comes out")
        set W.StatusText = MakeMsg(if (Msg <> "") then Msg else if (Have.Length >= 3) then "Ready to fuse! It takes your 3 weakest" else "You have {Have.Length} of 3 {TierName(T)} monsters at home")

    FuseLoop(P:player, W:WBP_FuseMachine)<suspends>:void =
        var Open:logic = true
        loop:
            if (not Open?) then break
            Pick := race:
                block:
                    UntilGone(P)
                    0
                block:
                    W.CloseBtnClick.Await()
                    0
                block:
                    W.PrevTierBtnClick.Await()
                    -1
                block:
                    W.NextTierBtnClick.Await()
                    1
                block:
                    W.FuseBtnClick.Await()
                    2
            if (Pick = 0):
                set Open = false
            else if (Pick = 2):
                Before := Bank(FuseUses, P)
                Msg := DoFuse(P)
                if (Bank(FuseUses, P) < Before) then set Open = false   # fused: close, so the result message and the lab are in view (zaiyh never saw it, playtest 6)
                # No free fusion: the FUSE press opens Epic's purchase window (odds are on this screen).
                if (Msg = "BUY", Low := FuseTiers[if (X := FuseTier[P]) then X else 0], Low < 5):   # nobody should pay V-Bucks for a cheap tier
                    FillFuse(P, W, "No free fusions left. Free fusions come from the Lucky Wheel")
                else if (Msg = "BUY", S := Store?, Row := S.Rows(3)[3]):
                    # Epic: no direct purchase prompts for restricted players; they can still open the Lab Store themselves.
                    FillFuse(P, W, if (S.NoPrompts(P)?) then "No free fusions left. Free fusions come from the Lucky Wheel" else S.Buy(P, Row))
                else:
                    FillFuse(P, W, Msg)
            else:
                Ti := if (X := FuseTier[P]) then X else 0
                N := FuseTiers.Length
                if (New := Mod[Ti + Pick + N, N], set FuseTier[P] = New) {}
                FillFuse(P, W, "")
        if (PUI := GetPlayerUI[P]) then PUI.RemoveWidget(W)
        if (set StandOpen[P] = false) {}

    DoFuse(P:player):string =
        Ti := if (X := FuseTier[P]) then X else 0
        T := if (X := FuseTiers[Ti]) then X else 5
        Have := FuseCandidates(P, T)
        Uses := Bank(FuseUses, P)
        if (Have.Length < 3):
            "You need 3 {TierName(T)} monsters at home"
        else if (Uses <= 0):
            "BUY"
        else if (L := LabOf[P], Lab := Labs[L], S0 := Have[0], S1 := Have[1], S2 := Have[2], set FuseUses[P] = Uses - 1):
            for (S : array{S0, S1, S2}, Slot := Lab.Slots[S]):
                Idx := L * ShelvesPerLab + S
                set Slot.Roll = false
                set Slot.Level = 1
                set Slot.WalkId += 1
                if (Jar := ShelfJars[Idx]) then Jar.Hide()
                HideShelfTag(Idx)
                ClearShelfMon(Idx)
            Dice := GetRandomFloat(0.0, 100.0)
            Odds := (60.0, 90.0)
            Rar := if (Dice < Odds(0)) then T else Min(T + 1, Rarities.Length - 1)
            Mut := if (Dice >= Odds(1)) then GetRandomInt(1, Mutations.Length - 1) else (if (Dice < Odds(0)) then RollJar(1.0, 1.0).Mutation else 0)
            Sp := if (R := Rarities[Rar], N := R.Pool.Length, N > 0, X := R.Pool[GetRandomInt(0, N - 1)]) then X else -1
            Roll := jar_roll{Rarity := Rar, Mutation := Mut, Species := Sp, Title := RollTitle(Rar)}
            if (Home := ShelfHome[L * ShelvesPerLab + S0]) then PlaceJar(L, S0, Roll, Home.Translation, -1)
            Milestone(P, Rar)
            SavePlayer(P)
            Notify(P, "FUSION: you made {JarLabel(Roll)}! It is on a plinth in your lab", ?Secs := 6.0)
            Cry(Roll, array{P})
            Print("ML fuse: 3 {TierName(T)} -> {JarLabel(Roll)} on plinth {S0}, model {if (ShelfMon[L * ShelvesPerLab + S0]?) then "ok" else "MISSING"}")
            if (Rar > T) then "JACKPOT! {JarLabel(Roll)}" else "You got {JarLabel(Roll)}"
        else ""

    # ---------- V-Bucks Lab Store hooks (called by lab_store in vbucks_store.verse) ----------
    Bank(M:[player]int, P:player)<transacts>:int = if (N := M[P]) then N else 0

    SetVip(P:player):void =
        if (not Vip[P]?, set Vip[P] = true):
            Notify(P, "VIP Lab Pass active: x2 lab cash, +10 s lock")
            if (Lab := Labs[LabOf[P]]):   # offline cash too
                set Lab.Pending += Lab.Offline
                set Lab.Offline *= 2.0

    # Each look = one PB_Look_<Theme> prop per lab (floor, walls, outside trim, Meshy hero props), shown only for its owner.
    LookCount:int = 5
    LookNames:[]string = array{"Plain", "Spiral", "Blood Moon", "Dragon Forge", "Toxic"}

    OwnsLook(P:player, K:int)<transacts>:logic =
        if (K = 0) then true
        else if (K = 4) then HasGoal(P, PageGoal + 2)   # page 2 = Toxic
        else if (Have := OwnedThemes[P], Have.Find[K]) then true
        else false

    ShowLook(L:int, K:int):void =
        for (J := 1..LookCount - 1, Pr := LookKits[L * (LookCount - 1) + J - 1]):
            if (J = K) then Pr.Show() else Pr.Hide()

    RestoreLook(L:int):void =
        K := if (Lab := Labs[L], P := Lab.Owner?, Lk := LookOf[P], OwnsLook(P, Lk)?) then Lk else 0
        Ev := EventLook(EventNow)
        ShowLook(L, if (Ev > 0) then Ev else K)   # Blood Moon / Toxic reskin every lab while they run

    EventLook(E:int)<transacts>:int = if (E = 0) then 2 else if (E = 1) then 4 else 0

    UseLook(P:player, K:int):void =
        if (OwnsLook(P, K)?, L := LabOf[P], set LookOf[P] = K):
            RestoreLook(L)
            SavePlayer(P)

    # V-Bucks looks are only known once the store has read the player's entitlements, so wait a moment first.
    LookWhenReady(P:player, L:int, K:int)<suspends>:void =
        RestoreLook(L)
        Sleep(3.0)
        if (LabOf[P] = L) then RestoreLook(L)

    OwnTheme(P:player, T:int):void =
        Have := if (H := OwnedThemes[P]) then H else array{}
        if (not Have.Find[T], set OwnedThemes[P] = Have + array{T}):
            Notify(P, "New lab look unlocked!")
            if (L := LabOf[P]) then RestoreLook(L)   # the store can answer later than LookWhenReady's 3 s: show the saved look now

    # 300 V-Bucks: rebirth right away without the Luck requirement (Luck still resets, like a normal rebirth).
    AddPremiumRebirths(P:player, N:int):void =
        for (I := 1..N) do Notify(P, RebirthNow(P, true))
    AddPaidLevels(P:player, N:int):void =
        if (set PaidLevels[P] = Bank(PaidLevels, P) + N) then Notify(P, "+{N} monster level(s): press +1 on any monster's card")
        SavePlayer(P)
    AddFuseUses(P:player, N:int):void =
        if (set FuseUses[P] = Bank(FuseUses, P) + N) then Notify(P, "+{N} free fusion(s): use them at the Fusion Machine")
        SavePlayer(P)

    # Wheel prize: one home monster gets a random mutation (a plain one if you have any). Weights = the belt's mutation odds.
    FreeMutation(P:player):void =
        if (L := LabOf[P], Lab := Labs[L]):
            var Pick:int = -1
            var PickMult:float = 0.0
            for (S -> Slot : Lab.Slots, Roll := Slot.Roll?, not IsJar[Roll], not Slot.Busy?, not Slot.Walking?, M := Mutations[Roll.Mutation], Pick < 0 or M.Mult < PickMult):
                set Pick = S
                set PickMult = M.Mult
            if (Slot := Lab.Slots[Pick], Roll := Slot.Roll?, Home := ShelfHome[L * ShelvesPerLab + Pick]):
                Rolled := GetRandomInt(1, Mutations.Length - 1)   # each equally likely: this exact rule is shown in the wheel odds
                Mut := if (NewM := Mutations[Rolled], OldM := Mutations[Roll.Mutation], NewM.Mult < OldM.Mult) then Roll.Mutation else Rolled   # keeps the better one
                New := jar_roll{Rarity := Roll.Rarity, Mutation := Mut, Species := Roll.Species, Trait := Roll.Trait, Title := Roll.Title}
                ReplaceShelfRoll(L, Pick, New)
                SavePlayer(P)
                Notify(P, "FREE MUTATION: you now have {JarLabel(New)}!")
            else:
                GiveWedge(P, 1)   # no monster at home: cash bag instead

    GiveLuck(P:player, N:int, Why:string):void =
        L := if (H := Luck[P]) then H else 0
        if (set Luck[P] = L + N):
            Notify(P, "{Why}: +{N} LUCK!")
            SavePlayer(P)

    # ---------- events ----------
    EventMins(Secs:float)<transacts>:int = if (F := Floor[Secs / 60.0]) then F else 0

    MeltIdx()<transacts>:int = Events.Length - 1
    # Seconds into this week's meltdown (0..MeltdownSeconds) or -1 when it isn't on. Epoch day 0 was a Thursday.
    MeltdownIn()<transacts>:float =
        if (MeltdownTestAt >= 0.0, not TestMeltDone?, T := GetSimulationElapsedTime() - GameStart - MeltdownTestAt, T >= 0.0, T < MeltdownSeconds) then T
        else if (W := Floor[GetSecondsSinceEpoch() - 2.0 * 86400.0 - MeltdownAt], M := Mod[W, 604800], M * 1.0 < MeltdownSeconds) then M * 1.0
        else -1.0
    # Seconds until the next weekly meltdown starts.
    MeltdownWait()<transacts>:float =
        if (W := Floor[GetSecondsSinceEpoch() - 2.0 * 86400.0 - MeltdownAt], M := Mod[W, 604800]) then 604800.0 - M * 1.0 else 0.0

    # The guaranteed ??? walks the belt halfway through the meltdown, by the real clock: the same moment in every server.
    BigAt()<transacts>:float = MeltdownSeconds * 0.5
    var LastBoard:string = ""
    BoardText()<transacts>:string =
        On := MeltdownIn()
        ToTest := MeltdownTestAt + GameStart - GetSimulationElapsedTime()   # below 0 without a test, or once it has begun
        Wait := if (ToTest > 0.0, not TestMeltDone?) then ToTest else MeltdownWait()
        if (On < 0.0) then "STARTS IN  {DayHour(Wait, ?Day := "")}"
        else if (On < BigAt()) then "??? IN  {MinSec(BigAt() - On)}"
        else "ON NOW  {MinSec(MeltdownSeconds - On)}"

    EventLoop()<suspends>:void =
        set GameStart = GetSimulationElapsedTime()
        set NextEventAt = GameStart + FirstEvent
        var Next:int = if (MeltdownTestAt >= 0.0) then BossIdx() - 1 else 0   # test schedule: DEEP FREEZE first, then Spiral Lord
        loop:
            Sleep(1.0)
            if (MeltdownIn() >= 0.0):
                RunEvent(MeltIdx(), MeltdownSeconds - MeltdownIn())
                if (MeltdownTestAt >= 0.0) then set TestMeltDone = true
            else if (GetSimulationElapsedTime() >= NextEventAt):
                RunEvent(Next, if (Next = BossIdx()) then BossSeconds else EventSeconds)
                set Next = Mod[Next + 1, MeltIdx()] or 0

    RunEvent(I:int, Secs:float)<suspends>:void =
        if (E := Events[I]):
            if (Sky := EventSkies[E.Sky]):
                Sky.Enable()
                Sky.FadeIn()
            set EventNow = I
            set EventLeft = Secs
            EventSound.Play()
            BigWave(E.Belt)
            if (MeltdownTestAt >= 0.0) then spawn{ ForceBelt(6 + (Mod[I, 3] or 0), ?Title := 1 + (Mod[I, 4] or 0)) }   # test schedule only: each event shows off one title
            if (E.Guest >= 0) then spawn{ ForceBelt(GuestRarity, ?Species := E.Guest) }
            EvLook := EventLook(I)   # Blood Moon / Toxic lab looks
            if (EvLook > 0) then for (L := 0..Doors.Length - 1) do ShowLook(L, EvLook)
            for (P : GetPlayspace().GetPlayers()) do Notify(P, "{E.Name} for {EventMins(Secs)} min! {E.Pitch}")
            if (E.Boss?, B := Boss?) then spawn{ B.Run() }
            if (I = MeltIdx()):
                spawn{ ForceBelt(if (GetRandomInt(1, 4) = 1) then 6 else 5) }   # 1 in 4 Secret, else Mythic
            var Tick:float = 0.0
            var BigStep:int = if (I = MeltIdx(), MeltdownIn() < BigAt()) then 0 else 2   # a server opened after the ??? came doesn't get its own
            loop:
                Sleep(1.0)
                set EventLeft -= 1.0
                if (BigStep = 0, MeltdownIn() >= BigAt() - 60.0):
                    set BigStep = 1
                    for (P : GetPlayspace().GetPlayers()) do Notify(P, "A ??? monster hits the belt in 1 minute. Get your cash ready!")
                if (BigStep = 1, MeltdownIn() >= BigAt()):
                    set BigStep = 2
                    EventSound.Play()
                    spawn{ ForceBelt(Rarities.Length - 1) }
                set Tick += 1.0
                if (E.Strike > 0, Tick >= StrikeEvery):
                    set Tick = 0.0
                    spawn{ Strike(E.Strike) }
                if (EventLeft <= 0.0) then break
                if (I <> MeltIdx(), MeltdownIn() >= 0.0) then break   # the meltdown cuts in
            set EventNow = -1
            set NextEventAt = GetSimulationElapsedTime() + EventGap
            for (L := 0..Doors.Length - 1) do RestoreLook(L)
            if (Sky := EventSkies[E.Sky]):
                Sky.FadeOut()
                Sleep(5.0)
                Sky.Disable()
            for (P : GetPlayspace().GetPlayers()) do Notify(P, "{E.Name} is over. Next event in {EventMins(EventGap)} min")

    # ---------- Spiral Lord (boss_fight.verse) ----------
    var Boss:?boss_fight = false
    var BossLive:logic = false
    BossIdx()<transacts>:int = MeltIdx() - 1   # second to last in Events
    RateOf(P:player):float = if (L := LabOf[P], Lab := Labs[L]) then LabRate(Lab) else 0.0
    PayCash(P:player, Sum:float, Why:string):void =
        if (C := Cash[P], set Cash[P] = C + Sum) then Notify(P, "{Why} +${Short(Sum)}")

    # ---------- the wave and event show (wave_show.verse) ----------
    var Stage:?wave_show = false

    # The colour everything glows in right now: the event's, else the mutation wave's, else 0.
    SceneNow()<transacts>:int = if (E := Events[EventNow]) then E.Belt else if (WaveOn()?) then WaveLook(WaveMut) else 0

    ShowLoop()<suspends>:void =
        if (Seg := BeltSegs[0]):
            G := Seg.GetTransform().Translation
            New := wave_show{Wall := WaveWall, Rain := Rain, RainSounds := RainSounds, Geysers := ShowProps(Geysers), Rocks := ShowProps(ShowRocks), Bolts := ShowProps(ShowBolts), Rumble := RumbleSound, Thunder := ThunderSound, Boom := MeteorSound, Ground := vector3{X := 0.0, Y := G.Y, Z := G.Z}}
            New.HideAll()
            BossRing.Hide()
            UniverseDome.Hide()
            SnowCover.Hide()
            for (O : MiniUniverses) do O.Hide()
            Fight := boss_fight{Game := Self, Orbs := ShowProps(MiniUniverses)}
            set Boss = option{Fight}
            set Stage = option{New}
            var Key:int = 0       # the look, +100 during an event (a Toxic Storm can end while a Toxic wave goes on)
            var SkyOn:int = -1    # index into WaveSkies
            loop:
                Sleep(0.5)
                Want := SceneNow()
                WantKey := if (EventNow >= 0) then Want + 100 else Want
                if (WantKey <> Key, P := GetPlayspace().GetPlayers()[0]):
                    set Key = WantKey
                    SetBelt(Want)
                    New.Start(P, Want)
                    if (WantKey = 107) then SnowCover.Show() else SnowCover.Hide()   # the winter event only, not the Frostbite wave
                    if (EventNow <> BossIdx()):   # his fight paints its own (ShowUniverse)
                        if (Want = 0 or WantKey = 107) then UniverseDome.Hide() else PaintSky(Want)   # winter has a real sky
                    WantSky := if (EventNow >= 0 or Want = 0) then -1 else Max(0, Want - 6)   # Toxic 2 -> 0, Frozen 7 -> 1, Shadow 8 -> 2
                    if (WantSky <> SkyOn):
                        if (Sky := WaveSkies[SkyOn]) then spawn{ SkyAway(Sky, SkyOn) }
                        set SkyOn = WantSky
                        set WaveSkyOn = WantSky
                        if (Sky := WaveSkies[SkyOn]):
                            Sky.Enable()
                            Sky.FadeIn()

    # The mood of an event is painted on the sky dome; the light on the ground and in the labs stays the normal day's
    # (playtest 5). Materials: uefn/event_sky_dome.py, the light: uefn/sky_events_calm.py.
    PaintSky(Look:int):void =
        UniverseDome.SetMaterial(SkyPaint(Look), ?Index := 0)
        UniverseDome.SetMaterial(Materials.MI_Sky_NoGalaxy{}, ?Index := 1)
        UniverseDome.Show()
    ShowUniverse():void =
        UniverseDome.SetMaterial(Materials.MI_Sky_Universe{}, ?Index := 0)
        UniverseDome.SetMaterial(Materials.MI_Sky_Galaxy{}, ?Index := 1)
        UniverseDome.Show()
    SkyPaint(Look:int):material =
        if (Look = 1) then Materials.MI_Sky_Blood{}
        else if (Look = 3) then Materials.MI_Sky_Demon{}
        else if (Look = 4) then Materials.MI_Sky_Meteor{}
        else if (Look = 5) then Materials.MI_Sky_Storm{}
        else if (Look = 6) then Materials.MI_Sky_Meltdown{}
        else if (Look = 7) then Materials.MI_Sky_Frozen{}
        else if (Look = 8) then Materials.MI_Sky_Shadow{}
        else Materials.MI_Sky_Toxic{}

    var WaveSkyOn:int = -1
    SkyAway(Sky:day_sequence_device, I:int)<suspends>:void =
        Sky.FadeOut()
        Sleep(5.0)
        if (WaveSkyOn <> I) then Sky.Disable()   # not when the same wave came back meanwhile

    BigWave(Look:int, ?Paid:logic = false):void =
        if (S := Stage?) then spawn{ S.Sweep(Look, ?Paid := Paid) }

    SetBelt(K:int):void =
        Mat := BeltMat(K)
        for (Seg : BeltSegs) do Seg.SetMaterial(Mat, ?Index := 4)   # slot 4 = the slime on top (MI_Lab_Slime); edges stay
    BeltMat(K:int):material =
        if (K = 1) then Materials.MI_Belt_Blood{}
        else if (K = 2) then Materials.MI_Belt_Toxic{}
        else if (K = 3) then Materials.MI_Belt_Demon{}
        else if (K = 4) then Materials.MI_Belt_Meteor{}
        else if (K = 5) then Materials.MI_Belt_Storm{}
        else if (K = 6) then Materials.MI_Belt_Meltdown{}
        else if (K = 7) then Materials.MI_Belt_Frozen{}
        else if (K = 8) then Materials.MI_Belt_Shadow{}
        else Materials.MI_Belt_Normal{}

    # Meltdown: one guaranteed Mythic/Secret walks the belt.
    ForceBelt(Rarity:int, ?Title:int = 0, ?Species:int = -1, ?Mut:int = -1)<suspends>:void =
        RideBelt(FreeBelt(), ?ForceRarity := Rarity, ?ForceTitle := Title, ?ForceSpecies := Species, ?ForceMut := Mut)

    # The next free belt slot, waiting for one if all are out.
    FreeBelt()<suspends>:belt_item =
        loop:
            for (I -> Item : BeltItems, I < BeltRoom(), not Item.Active?) do return Item
            Sleep(0.2)

    # A meteor / lightning bolt hits one random monster at home that doesn't have a trait yet.
    Strike(Trait:int)<suspends>:void =
        var Hits:[]tuple(int, int) = array{}
        for (L -> Lab : Labs, Lab.Owner?, S -> Slot : Lab.Slots, Roll := Slot.Roll?, Roll.Trait = 0, not IsJar[Roll], not Slot.Busy?, not Slot.Walking?):
            set Hits += array{(L, S)}
        if (Hit := Hits[GetRandomInt(0, Hits.Length - 1)], Home := ShelfHome[Hit(0) * ShelvesPerLab + Hit(1)]):
            At := vector3{X := Home.Translation.X, Y := Home.Translation.Y, Z := StrikeRoofZ}
            if (Trait = 7):
                Up := vector3{X := 900.0, Y := 500.0, Z := 3000.0}
                Rock := SpawnProp(MeteorProp, transform{Translation := At + Up, Rotation := IdentityRotation(), Scale := vector3{X := 3.0, Y := 3.0, Z := 3.0}})
                if (M := Rock(0)?):
                    M.MoveTo(At + vector3{X := 0.0, Y := 0.0, Z := 60.0}, IdentityRotation(), 0.9)
                    if (S := Stage?, P := GetPlayspace().GetPlayers()[0]) then S.Bang(P, At, 4)
                    M.Dispose()
            else:
                Flash := SpawnProp(BoltProp, transform{Translation := At, Rotation := IdentityRotation(), Scale := vector3{X := 1.0, Y := 1.0, Z := 1.0}})
                if (B := Flash(0)?):
                    ThunderSound.Play()
                    for (N := 1..3):
                        B.Show()
                        Sleep(0.08)
                        B.Hide()
                        Sleep(0.08)
                    B.Dispose()
            # re-check: it may have been sold, stolen or picked up while the strike fell
            if (Lab := Labs[Hit(0)], Slot := Lab.Slots[Hit(1)], Roll := Slot.Roll?, Roll.Trait = 0, not IsJar[Roll], not Slot.Busy?, not Slot.Walking?, P := Lab.Owner?):
                New := jar_roll{Rarity := Roll.Rarity, Mutation := Roll.Mutation, Species := Roll.Species, Trait := Trait, Title := Roll.Title}
                ReplaceShelfRoll(Hit(0), Hit(1), New)
                SavePlayer(P)
                What := if (Trait = 7) then "A METEOR" else "LIGHTNING"
                Notify(P, "{What} hit your lab: you now have {JarLabel(New)}!")

    # Swap the monster on a shelf for a changed roll (new mutation / trait), keeping its level.
    ReplaceShelfRoll(L:int, S:int, New:jar_roll):void =
        if (Lab := Labs[L], Slot := Lab.Slots[S], Home := ShelfHome[L * ShelvesPerLab + S]):
            Lv := Slot.Level
            Idx := L * ShelvesPerLab + S
            set Slot.Roll = false
            set Slot.WalkId += 1
            if (Jar := ShelfJars[Idx]) then Jar.Hide()
            HideShelfTag(Idx)
            ClearShelfMon(Idx)
            PlaceJar(L, S, New, Home.Translation, -1)
            if (Again := Lab.Slots[S]) then set Again.Level = Lv
            RefreshShelfTag(L, S)

    # Right-side HUD list and the sky sign.
    EventsText()<transacts>:string =
        Now := if (E := Events[EventNow]) then "{E.Name}  {MinSec(EventLeft)}" else "NO EVENT"
        Nxt := if (EventNow >= 0) then "" else "\nNEXT EVENT  {MinSec(NextEventAt - GetSimulationElapsedTime())}"
        Melt := if (EventNow = MeltIdx()) then "" else "\nLAB MELTDOWN  {DayHour(MeltdownWait())}"
        "{Now}{Nxt}{Melt}"
    SkyText()<transacts>:string =
        if (E := Events[EventNow]) then "{E.Name}\n{MinSec(EventLeft)}"
        else if (MeltdownWait() < 3600.0) then "LAB MELTDOWN IN\n{MinSec(MeltdownWait())}"
        else "NEXT EVENT\n{MinSec(NextEventAt - GetSimulationElapsedTime())}"
    DayHour(Secs:float, ?Day:string = "SAT  ")<transacts>:string =
        T := if (F := Floor[Secs]) then F else 0
        D := Quotient[T, 86400] or 0
        H := Quotient[Mod[T, 86400] or 0, 3600] or 0
        if (D > 0) then "{Day}{D}d {H}h" else if (H > 0) then "{H}h {Quotient[Mod[T, 3600] or 0, 60] or 0}m" else MinSec(Secs)

    # ---------- luck ----------
    # The belt is shared, so it rolls with the best luck in the server (solo: yours).
    CurEvent()<transacts>:event_info =
        if (E := Events[EventNow]) then E else event_info{Name := "", Sky := -1, Luck := 0, MutBoost := 1.0, Featured := -1, Pitch := ""}
    WaveOn()<transacts>:logic = if (WaveMut >= 0, GetSimulationElapsedTime() < WaveEnds) then true else false
    # The belt's featured mutations right now: the wave's and the event's (a wave no longer switches the event's off).
    BeltFeatured()<transacts>:[]int =
        Ev := CurEvent()
        if (WaveOn()?) then array{WaveMut, Ev.Featured} else array{Ev.Featured}
    BeltMutBoost()<transacts>:float = if (WaveOn()?) then Max(CurEvent().MutBoost, 3.0) else CurEvent().MutBoost

    BeltLuck()<transacts>:int =
        var Best:int = 0
        for (P -> L : Luck, P.IsActive[], L > Best) do set Best = L
        Best

    LuckTier(L:int)<transacts>:int = if (Q := Quotient[L, 25]) then Q + 1 else 1

    # Price of the next N luck points starting from luck L.
    LuckPrice(L:int, N:int)<transacts>:float =
        var Sum:float = 0.0
        for (K := L..L + N - 1) do set Sum += LuckBase * Pow(LuckGrowth, K * 1.0)
        Sum

    # One button opens the UPGRADE LUCK screen; it stays open (and freezes you) until X / back.
    OpenLuckShop(A:agent):void =
        if (P := player[A], NoScreen[P], PUI := GetPlayerUI[P], set LuckOpen[P] = true):
            W := if (Old := LuckShops[P]) then Old else WBP_LuckShop{}
            if (set LuckShops[P] = W) {}
            FillLuck(P, W, "")
            PUI.AddWidget(W, player_ui_slot{InputMode := ui_input_mode.All})
            spawn{ LuckLoop(P, W) }

    FillLuck(P:player, W:WBP_LuckShop, Msg:string):void =
        L := if (H := Luck[P]) then H else 0
        N0 := if (N := LuckAmounts[0]) then N else 1
        N1 := if (N := LuckAmounts[1]) then N else 5
        N2 := if (N := LuckAmounts[2]) then N else 10
        N3 := if (N := LuckAmounts[3]) then N else 100
        set W.Row0To = MakeMsg("{L} > {L + N0}")
        set W.Row1To = MakeMsg("{L} > {L + N1}")
        set W.Row2To = MakeMsg("{L} > {L + N2}")
        set W.Row3To = MakeMsg("{L} > {L + N3}")
        set W.Row0Price = MakeMsg("${Short(LuckPrice(L, N0))}")
        set W.Row1Price = MakeMsg("${Short(LuckPrice(L, N1))}")
        set W.Row2Price = MakeMsg("${Short(LuckPrice(L, N2))}")
        set W.Row3Price = MakeMsg("${Short(LuckPrice(L, N3))}")
        set W.StatusText = MakeMsg(if (Msg = "") then "Luck {L}: rarer monsters, most of all from the Star Side" else Msg)

    LuckLoop(P:player, W:WBP_LuckShop)<suspends>:void =
        var Open:logic = true
        loop:
            if (not Open?) then break
            Row := race:
                block:
                    UntilGone(P)
                    -1
                block:
                    W.Buy0Click.Await()
                    0
                block:
                    W.Buy1Click.Await()
                    1
                block:
                    W.Buy2Click.Await()
                    2
                block:
                    W.Buy3Click.Await()
                    3
                block:
                    W.CloseBtnClick.Await()
                    -1
            if (Row < 0):
                set Open = false
            else if (N := LuckAmounts[Row]):
                FillLuck(P, W, BuyLuck(P, N))
        if (PUI := GetPlayerUI[P]) then PUI.RemoveWidget(W)
        if (set LuckOpen[P] = false) {}

    BuyLuck(P:player, N:int):string =
        L := if (H := Luck[P]) then H else 0
        Price := LuckPrice(L, N)
        if (C := Cash[P], C >= Price, set Cash[P] = C - Price, set Luck[P] = L + N):
            SavePlayer(P)
            "LUCK {L + N}! Rarer monsters on the belt"
        else:
            "Need ${Short(Price)} for +{N} luck"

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
            for (I -> Item : BeltItems, Free < 0, I < BeltRoom(), not Item.Active?) do set Free = I
            if (Item := BeltItems[Free]) then spawn{ RideBelt(Item) }

    # Star Side spawns use the same belt slots; they start at the gate and walk the path onto the main belt.
    RunStarSide()<suspends>:void =
        if (Gate := StarGates[0]):
            loop:
                Demon := if (E := Events[EventNow], E.FeaturedTrait > 0) then true else false
                Sleep(if (Demon?) then StarEvery * 0.7 else StarEvery)   # faster than this and the belt has no room (21 spots)
                Item := FreeBelt()
                AsJar := if (JarProps.Length > 0, GetRandomFloat(0.0, 1.0) < JarChance) then true else false
                spawn{ RideBelt(Item, ?FromGate := option{Gate.GetTransform().Translation + vector3{X := 0.0, Y := 0.0, Z := 60.0}}, ?AsJar := AsJar) }

    # When each monster reaches the point where the star lane joins the belt. All walk at one speed, so arriving MergeGap apart
    # there keeps them apart everywhere (playtest 5: two monsters inside each other).
    var MergeTimes:[]float = array{}
    MergeGap:float = 1.3   # seconds = 5.7 m

    WaitForGap(ToMerge:float)<suspends>:void =
        loop:
            Now := GetSimulationElapsedTime()
            Near := for (T : MergeTimes, Abs(T - Now - ToMerge) < MergeGap) do T
            if (Near.Length = 0):
                set MergeTimes = (for (T : MergeTimes, T > Now - MergeGap) do T) + array{Now + ToMerge}
                return
            Sleep(0.25)

    RideBelt(Item:belt_item, ?FromGate:?vector3 = false, ?ForceRarity:int = -1, ?ForceTitle:int = 0, ?ForceSpecies:int = -1, ?ForceMut:int = -1, ?AsJar:logic = false)<suspends>:void =
        if (Jar := BeltJars[Item.Index], B := BeltButtons[Item.Index]):
            Ev := CurEvent()
            Feat := BeltFeatured()
            MutB := BeltMutBoost()
            Feat0 := if (F := Feat[0]) then F else -1
            Feat1 := if (F := Feat[1]) then F else -1
            set Item.Roll = if (FromGate?) then RollStar(BeltLuck() + Ev.Luck, MutB, Feat0, ?FeaturedTrait := Ev.FeaturedTrait, ?Featured2 := Feat1) else RollLucky(BeltLuck() + Ev.Luck, MutB, Feat0, ?Featured2 := Feat1)
            if (Ev.Guest >= 0, Item.Roll.Rarity = GuestRarity, GetRandomFloat(0.0, 1.0) < GuestShare):
                set Item.Roll = jar_roll{Rarity := GuestRarity, Mutation := Item.Roll.Mutation, Species := Ev.Guest, Trait := Item.Roll.Trait, Title := Item.Roll.Title}
            if (ForceRarity >= 0, R := Rarities[ForceRarity], Sp := (if (ForceSpecies >= 0) then ForceSpecies else R.Pool[GetRandomInt(0, R.Pool.Length - 1)])):
                set Item.Roll = jar_roll{Rarity := ForceRarity, Mutation := if (ForceMut >= 0) then ForceMut else Item.Roll.Mutation, Species := Sp, Trait := Item.Roll.Trait, Title := if (ForceTitle > 0) then ForceTitle else RollTitle(ForceRarity)}
            if (AsJar?) then set Item.Roll = RollJarTier()
            set Item.Active = true
            # Star lane (zaiyh 2026-12-21, like STB's clover lane): gate -> forward along the lane -> turn -> onto the main belt.
            Merge := BeltStart() + vector3{X := StarMergeAt, Y := 0.0, Z := 0.0}
            Start := if (G := FromGate?) then vector3{X := G.X, Y := G.Y, Z := BeltStart().Z} else BeltStart()
            Corner := vector3{X := Merge.X, Y := Start.Y, Z := Merge.Z}
            End := BeltStart() + vector3{X := BeltLength, Y := 0.0, Z := 0.0}
            # Same walking speed on every leg: belt seconds per unit of length.
            PerCm := BeltSeconds / BeltLength
            Leg0 := if (FromGate?) then Distance(Start, Corner) * PerCm else 0.0
            Leg1 := if (FromGate?) then Distance(Corner, Merge) * PerCm else 0.0
            Leg2 := if (FromGate?) then (BeltLength - StarMergeAt) * PerCm else BeltSeconds
            Low := vector3{X := 0.0, Y := 0.0, Z := 60.0}
            WaitForGap(if (FromGate?) then Leg0 + Leg1 else StarMergeAt * PerCm)
            Jar.SetMaterial(AuraMaterial(Item.Roll))
            if (Jar.TeleportTo[RingAt(Start, IdentityRotation(), ?Sc := AuraScale(Item.Roll))]) {}
            if (B.TeleportTo[Start + BtnUp, IdentityRotation()]) {}
            Jar.Show()
            ClearBeltMon(Item.Index)
            NewMon := SpawnMon(Item.Roll, Start, BeltRot())
            if (set BeltMon[Item.Index] = NewMon) {}
            set Item.Fx = AddFx(Item.Roll, NewMon, ?Rides := true)
            ShowTag(BeltKey(Item.Index), Item.Roll, Start, true)
            if (IsHype(Item.Roll)?) then AnnounceRare(Item.Roll)
            B.Enable()
            B.SetInteractionText(MakeMsg("Buy {JarLabel(Item.Roll)} ${Short(JarCost(Item.Roll))}"))
            race:
                Item.Bought.Await()
                block:
                    if (Leg0 > 0.0) then RideLeg(Item, Corner, Low, Leg0, ?Rot := BeltRot())
                    if (Leg1 > 0.0) then RideLeg(Item, Merge, Low, Leg1, ?Rot := TurnRot())
                    RideLeg(Item, End, Low, Leg2, ?Rot := BeltRot())
            Park(Item.Index)

    # Buy prompt sits on the monster's body, not at its feet (zaiyh 2026-12-21).
    BtnUp:vector3 = vector3{X := 0.0, Y := 0.0, Z := 40.0}
    # Facing for the star lane's turn leg (walking toward the main belt, -Y).
    TurnRot()<transacts>:rotation = MakeRotationFromYawPitchRollDegrees(180.0, 0.0, 0.0)

    RideLeg(Item:belt_item, To:vector3, Low:vector3, Secs:float, ?Rot:rotation = BeltRot())<suspends>:void =
        if (Jar := BeltJars[Item.Index], B := BeltButtons[Item.Index]):
            Here := Jar.GetTransform().Translation + vector3{X := 0.0, Y := 0.0, Z := 34.0}   # undoes RingAt
            if (M := BeltMon[Item.Index]?, M.TeleportTo[M.GetTransform().Translation, Aim(Item.Roll, Rot)]) {}
            sync:
                Glide(Jar, RingAt(To, IdentityRotation()).Translation, IdentityRotation(), Secs)
                B.MoveTo(To + BtnUp, IdentityRotation(), Secs)
                block:
                    if (M := BeltMon[Item.Index]?) then Glide(M, FeetAt(To), Aim(Item.Roll, Rot), Secs)
                GlideFx(Item, 0, FeetAt(To), Secs)
                GlideFx(Item, 1, FeetAt(To), Secs)
                RideTag(BeltKey(Item.Index), Item.Roll, Here, To, Secs)

    # A belt monster's effect gets the same ride as the monster: one order per leg (it was 10 moves a second per effect). If it
    # isn't on its monster after a second, this one and every later one follow the old way (FollowFx).
    GlideFx(Item:belt_item, N:int, To:vector3, Secs:float)<suspends>:void =
        if (FxGlide?, Fx := Item.Fx[N], Fx.IsValid[], M := BeltMon[Item.Index]?):
            X := M.GetTransform()
            if (Fx.TeleportTo[X.Translation, X.Rotation]) {}
            if (SmoothBelt?, Secs > 2.0, Anim := Fx.GetAnimationController[]):
                Anim.SetAnimation(array{keyframe_delta{DeltaLocation := To - X.Translation, DeltaRotation := IdentityRotation(), DeltaScale := vector3{X := 1.0, Y := 1.0, Z := 1.0}, Time := Secs, Interpolation := InterpolationTypes.Linear}}, ?Mode := animation_mode.OneShot)
                Anim.Play()
                Sleep(1.0)
                if (Fx.IsValid[], M.IsValid[]):
                    Off := Distance(Fx.GetTransform().Translation, M.GetTransform().Translation)
                    if (Off > 150.0):
                        if (FxGlide?) then Print("ML belt: effects smooth off, {Off} cm out")
                        set FxGlide = false
                        Anim.Stop()   # it would fight the moves
            else:
                Fx.MoveTo(To, X.Rotation, Secs)

    # A straight ride drawn on every frame (MoveTo only moves on server ticks, which looks choppy). After a second it checks the
    # prop is where it should be; if not, this one and every later ride use MoveTo.
    Glide(Prop:creative_prop, To:vector3, Rot:rotation, Secs:float)<suspends>:void =
        From := Prop.GetTransform().Translation
        if (SmoothBelt?, Secs > 2.0, Anim := Prop.GetAnimationController[]):
            var Going:logic = true
            defer:
                if (Going?) then Anim.Stop()   # bought on the way
            Anim.SetAnimation(array{keyframe_delta{DeltaLocation := To - From, DeltaRotation := IdentityRotation(), DeltaScale := vector3{X := 1.0, Y := 1.0, Z := 1.0}, Time := Secs, Interpolation := InterpolationTypes.Linear}}, ?Mode := animation_mode.OneShot)
            Anim.Play()
            Sleep(1.0)
            Off := Distance(Prop.GetTransform().Translation, From + (To - From) * (1.0 / Secs))
            if (Off > 150.0):
                if (SmoothBelt?) then Print("ML belt: smooth off, {Off} cm out")
                set SmoothBelt = false
                set Going = false
                Anim.Stop()   # it would fight the move; it also puts the prop back at the start
                if (Prop.TeleportTo[From + (To - From) * (1.0 / Secs), Rot]) {}
                Prop.MoveTo(To, Rot, Secs - 1.0)
            else:
                Sleep(Secs - 1.0)
                set Going = false
        else:
            Prop.MoveTo(To, Rot, Secs)

    BeltPressed(A:agent, I:int):void =
        if (P := player[A], Item := BeltItems[I], Item.Active?, L := LabOf[P], Lab := Labs[L]):
            Cost := JarCost(Item.Roll)
            if (C := Cash[P], C < Cost):
                Notify(P, "Need ${Short(Cost)}")
            else if (S := FreeShelf[Lab], C := Cash[P], Jar := BeltJars[I]):
                if (set Cash[P] = C - Cost) {}
                From := MonPos(BeltMon, I, Jar)
                set Item.Active = false
                Item.Bought.Signal()
                PlaceJar(L, S, Item.Roll, From, -1)
                Cry(Item.Roll, array{P})
                Notify(P, if (IsJar[Item.Roll]) then "Bought {JarLabel(Item.Roll)}! It opens in your lab" else "Bought {JarLabel(Item.Roll)}!")
                QuestStep(P, 0)
                Milestone(P, Item.Roll.Rarity)
                SavePlayer(P)
            # Full shelves: the new monster replaces your weakest, which sells back for half its price (solo progression).
            else if (S := WeakestShelf[Lab], Slot := Lab.Slots[S], Old := Slot.Roll?, JarIncome(Item.Roll) > JarIncome(Old) * LevelMult(Slot.Level) * 1.2, C := Cash[P], Jar := BeltJars[I]):
                Back := SellValue(Old, Slot.Level)   # same as selling it on its card: levels paid back too
                if (set Cash[P] = C - Cost + Back) {}
                From := MonPos(BeltMon, I, Jar)
                set Item.Active = false
                Item.Bought.Signal()
                set Slot.WalkId += 1
                set Slot.Walking = false
                PlaceJar(L, S, Item.Roll, From, -1)
                Cry(Item.Roll, array{P})
                Notify(P, "Bought {JarLabel(Item.Roll)}! Sold {JarLabel(Old)} for ${Short(Back)}")
                QuestStep(P, 0)
                Milestone(P, Item.Roll.Rarity)
                SavePlayer(P)
            else:
                Notify(P, "Shelves full: nothing weaker to swap out")

    # ---------- shelves ----------
    FreeShelf(Lab:lab)<decides><transacts>:int =
        var Found:int = -1
        for (S -> Slot : Lab.Slots, Found < 0, not Slot.Roll?, not Slot.Busy?) do set Found = S
        Found >= 0
        Found

    # Your lowest-earning monster that is home (not being stolen or walking): what a better buy replaces.
    WeakestShelf(Lab:lab)<decides><transacts>:int =
        var Found:int = -1
        var Low:float = 0.0
        for (S -> Slot : Lab.Slots, Roll := Slot.Roll?, not IsJar[Roll], not Slot.Busy?, not Slot.Walking?, Found < 0 or JarIncome(Roll) * LevelMult(Slot.Level) < Low):
            set Found = S
            set Low = JarIncome(Roll) * LevelMult(Slot.Level)
        Found >= 0
        Found

    # Where a stolen monster earning Inc goes: a free plinth, else your weakest one's (same rule as a belt buy). Fails if neither.
    SpotFor(Lab:lab, Inc:float)<decides><transacts>:int =
        if (S := FreeShelf[Lab]) then S
        else:
            S := WeakestShelf[Lab]
            Slot := Lab.Slots[S]
            Old := Slot.Roll?
            Inc > JarIncome(Old) * LevelMult(Slot.Level) * 1.2
            S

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
            set Slot.Level = 1
            set Slot.OpensIn = JarSecs
            if (Owner := Lab.Owner?, not IsJar[Roll]) then LogFound(Owner, Roll)
            Idx := L * ShelvesPerLab + S
            Jar.SetMaterial(AuraMaterial(Roll))
            if (Jar.TeleportTo[RingAt(From, Home.Rotation, ?Sc := AuraScale(Roll))]) {}
            Jar.Show()
            ShowTag(Idx, Roll, From, false)
            ClearShelfMon(Idx)
            NewMon := SpawnMon(Roll, From, ShelfRot(Idx))
            if (set ShelfMon[Idx] = NewMon) {}
            AddFx(Roll, NewMon)
            if (DistanceXY(From, Home.Translation) > 5.0 or Abs(From.Z - Home.Translation.Z) > 5.0):
                StartWalk(L, S, From, InLab)

    # ---------- Mystery Jar ----------
    # A jar at home counts down over its lid, then opens. Being stolen or walking pauses it; a thief's lab starts it over (PlaceJar).
    JarLoop()<suspends>:void =
        loop:
            Sleep(1.0)
            for (L -> Lab : Labs, Lab.Owner?, S -> Slot : Lab.Slots, Roll := Slot.Roll?, IsJar[Roll], not Slot.Busy?, not Slot.Walking?):
                set Slot.OpensIn -= 1.0
                if (Slot.OpensIn <= 0.0) then spawn{ OpenJar(L, S, Roll.Rarity) }
                else if (T := TagOf(L * ShelvesPerLab + S)?) then T.SetText(MakeMsg("{JarName(Roll)}\nOPENS IN\n{SecsText(Slot.OpensIn)}"))

    # Shakes while names flick past, bursts, and the monster stands there. The roll happens at the burst and is saved right away.
    OpenJar(L:int, S:int, Rarity:int)<suspends>:void =
        Idx := L * ShelvesPerLab + S
        if (Lab := Labs[L], P := Lab.Owner?, Slot := Lab.Slots[S], Home := ShelfHome[Idx], Asset := JarProps[(Rarity - 2) * 3 + 2]):
            set Slot.Walking = true   # from here nobody can take it
            set Slot.WalkId += 1
            Id := Slot.WalkId
            set JarsOpen += 1
            Lucky := if (Held := Slot.Roll?, Held.Species = CalJarSpecies) then true else false   # the calendar's day-7 jar
            X := if (Old := ShelfMon[Idx]?) then Old.GetTransform() else Home   # no prop (island full): it still opens
            ClearShelfMon(Idx)
            Shell := SpawnProp(Asset, X)(0)
            if (set ShelfMon[Idx] = Shell) {}
            if (JarRattle.TeleportTo[Home.Translation, IdentityRotation()]) {}
            JarRattle.Play()
            var T:float = 0.0
            loop:
                if (T >= JarBurstAt or Slot.WalkId <> Id) then break
                if (R := Rarities[GetRandomInt(Rarity, Min(if (Lucky?) then 6 else Rarity + 1, Rarities.Length - 1))], Sp := R.Pool[GetRandomInt(0, R.Pool.Length - 1)], Name := MonsterNames[Sp], Tag := TagOf(Idx)?):
                    Tag.SetText(MakeMsg("{R.Name}\n{Name}?"))
                Step := Min(0.1 + 0.1 * T, JarBurstAt - T)
                set T += Max(0.02, Step)
                Sleep(Max(0.02, Step))
            if (Slot.WalkId = Id):   # the owner is still here
                if (set ShelfMon[Idx] = false) {}   # the pieces keep flying while the monster appears
                New := OpenRoll(Rarity, ?Lucky := Lucky)
                set Slot.Walking = false
                PlaceJar(L, S, New, Home.Translation, -1)
                if (JarBurst.TeleportTo[Home.Translation, IdentityRotation()]) {}
                JarBurst.Play()
                Cry(New, array{P})
                Milestone(P, New.Rarity)
                SavePlayer(P)
                Notify(P, if (New.Rarity > Rarity) then "LUCKY! Your jar had {JarLabel(New)}!" else "Your jar had {JarLabel(New)}!")
                if (IsHype(New)?) then for (Q : GetPlayspace().GetPlayers(), Q <> P) do Notify(Q, "Someone's Mystery Jar had {JarLabel(New)}!")
                Sleep(1.1)
                if (Prop := Shell?) then Prop.Dispose()
            set JarsOpen -= 1

    # ---------- walking home ----------
    # Models face +Y at yaw 0, so facing direction D needs yaw = atan2(-D.X, D.Y).
    FaceTo(From:vector3, To:vector3)<transacts>:rotation =
        MakeRotationFromYawPitchRollDegrees(RadiansToDegrees(ArcTan(From.X - To.X, To.Y - From.Y)), 0.0, 0.0)

    # +1 if lab L's door is on the +Y side of its plinths, else -1.
    DoorSide(L:int)<transacts>:float =
        if (D := Doors[L], H := ShelfHome[L * ShelvesPerLab], D.GetTransform().Translation.Y < H.Translation.Y) then -1.0 else 1.0

    # Door waypoints in home coords on the floor (barrier origin = floor): Out = in front of the door, In = just inside.
    DoorPoint(L:int, Offset:float)<transacts>:vector3 =
        if (D := Doors[L]):
            P := D.GetTransform().Translation
            vector3{X := P.X, Y := P.Y + DoorSide(L) * Offset, Z := P.Z + 35.0}
        else vector3{}

    WalkLane:float = 560.0   # cm from the middle of the belt: clear of its rail (412) and the shops (950)
    WalkBack:float = 1750.0  # behind the shops (1549), in front of the trees

    Pt(X:float, Y:float, Z:float)<transacts>:vector3 = vector3{X := X, Y := Y, Z := Z}

    # The way from anywhere on the map to the front of a lab's door: round the shops, down a crosswalk, over the belt only from lane to
    # lane (WalkPath leaps it). Straight lines went through shops, trees and the belt's rail. Same maths, checked over the whole map:
    # uefn/walk_path_check.py. A shop, tank or tree that moves must be changed there too.
    WayTo(Out:vector3, Door:vector3, Z:float)<transacts>:[]vector3 =
        Side := if (Door.Y < 0.0) then -1.0 else 1.0
        At := if (Out.Y < 0.0) then -1.0 else 1.0
        X := Clamp(Out.X, 250.0, 12500.0)                      # out from beside the tanks or the star gate
        if (Abs(Out.Y) < 420.0):                               # on the belt: the first hop goes over its rail
            array{Pt(Clamp(Out.X, 100.0, 13000.0), Side * WalkLane, Z), Pt(Door.X, Side * WalkLane, Z)}
        else if (Abs(Out.Y) <= 1250.0):                        # between the belt and the shops
            array{Pt(X, Out.Y, Z), Pt(X, At * WalkLane, Z), Pt(X, Side * WalkLane, Z), Pt(Door.X, Side * WalkLane, Z)}
        else if (At = Side):                                   # along the backs of the shops
            array{Pt(X, Out.Y, Z), Pt(X, At * WalkBack, Z), Pt(Door.X, At * WalkBack, Z)}
        else:                                                  # behind the shops on the other side: round them by the closest crosswalk
            var Cross:float = Door.X
            for (D : Doors, DX := D.GetTransform().Translation.X, Abs(DX - X) < Abs(Cross - X)) do set Cross = DX
            array{Pt(X, Out.Y, Z), Pt(X, At * WalkBack, Z), Pt(Cross, At * WalkBack, Z), Pt(Cross, At * WalkLane, Z), Pt(Cross, Side * WalkLane, Z), Pt(Door.X, Side * WalkLane, Z)}

    StartWalk(L:int, S:int, From:vector3, InLab:int):void =
        if (Lab := Labs[L], Slot := Lab.Slots[S], Home := ShelfHome[L * ShelvesPerLab + S]):
            set Slot.Walking = true
            set Slot.WalkId += 1
            GroundZ := DoorPoint(L, 0.0).Z
            LabFloor := vector3{X := 0.0, Y := 0.0, Z := 30.0}   # a lab's floor is this much higher than the grass
            H := Home.Translation
            Door := DoorPoint(L, 300.0)
            Front := vector3{X := H.X, Y := H.Y + DoorSide(L) * 110.0, Z := GroundZ} + LabFloor
            var Rest:[]vector3 = array{}
            if (InLab <> L):
                var Out:vector3 = From
                if (InLab >= 0):
                    set Out = DoorPoint(InLab, 300.0)
                    set Rest += array{DoorPoint(InLab, -150.0) + LabFloor, Out}
                set Rest += WayTo(Out, Door, GroundZ)
                set Rest += array{Door, DoorPoint(L, -150.0) + LabFloor}
            set Rest += array{vector3{X := Door.X, Y := Front.Y, Z := Front.Z}, Front}   # centre aisle, then sideways: no plinth clipping
            # first: hop down to the floor a little way toward the next point (clears the belt edge)
            Next := if (R0 := Rest[0]) then R0 else Front
            Dir := vector3{X := Next.X - From.X, Y := Next.Y - From.Y, Z := 0.0}
            Len := Max(Dir.Length(), 1.0)
            Hop := if (InLab < 0, Abs(From.Y) < 420.0) then Len else Min(120.0, Len)   # on the belt: all the way over its rail
            Down := vector3{X := From.X + Dir.X / Len * Hop, Y := From.Y + Dir.Y / Len * Hop, Z := if (InLab >= 0) then Front.Z else GroundZ}
            spawn{ WalkPath(L, S, Slot.WalkId, array{Down} + Rest, H) }

    WalkPath(L:int, S:int, Id:int, Path:[]vector3, Home:vector3)<suspends>:void =
        Idx := L * ShelvesPerLab + S
        for (N -> To : Path):
            if (N = 1, Lab := Labs[L], Slot := Lab.Slots[S], Slot.WalkId = Id, Roll := Slot.Roll?) then SwapShelfMon(Idx, Roll, true)   # landed: start the walk loop
            if (Lab := Labs[L], Slot := Lab.Slots[S], Slot.WalkId = Id, M := ShelfMon[Idx]?, Ring := ShelfJars[Idx]):
                Cur := M.GetTransform().Translation + vector3{X := 0.0, Y := 0.0, Z := 35.0}
                if (N = 0):   # drop / hop down to the floor, already facing the way it will walk
                    if (DistanceXY(Cur, To) > 200.0):   # off the belt: a leap that clears its 63 cm rail
                        Peak := Cur + (To - Cur) * 0.7
                        StepTo(Idx, M, Ring, vector3{X := Peak.X, Y := Peak.Y, Z := Max(Cur.Z, To.Z) + 130.0}, FaceTo(Cur, To), 0.5)
                        StepTo(Idx, M, Ring, To, FaceTo(Cur, To), 0.3)
                    else:
                        Fall := Abs(Cur.Z - To.Z)
                        StepTo(Idx, M, Ring, To, FaceTo(Cur, To), Clamp(Fall / 600.0, 0.25, 0.6))
                else if (DistanceXY(Cur, To) > 5.0):
                    Face := FaceTo(Cur, To)
                    M.MoveTo(M.GetTransform().Translation, (if (Roll := Slot.Roll?) then Aim(Roll, Face) else Face), 0.2)   # turn first, then walk
                    if (Cur.Y * To.Y < 0.0):   # lane to lane: one leap over the belt and both its rails
                        StepTo(Idx, M, Ring, Pt((Cur.X + To.X) * 0.5, 0.0, To.Z + 260.0), Face, 0.45)
                        StepTo(Idx, M, Ring, To, Face, 0.4)
                    else:
                        StepTo(Idx, M, Ring, To, Face, DistanceXY(Cur, To) / WalkSpeed)
        # back to the idle loop, hop up onto the plinth and turn to face out
        if (Lab := Labs[L], Slot := Lab.Slots[S], Slot.WalkId = Id, Roll := Slot.Roll?) then SwapShelfMon(Idx, Roll, false)
        if (Lab := Labs[L], Slot := Lab.Slots[S], Slot.WalkId = Id):
            if (M := ShelfMon[Idx]?, Ring := ShelfJars[Idx]):
                Cur := M.GetTransform().Translation + vector3{X := 0.0, Y := 0.0, Z := 35.0}
                Peak := vector3{X := (Cur.X + Home.X) * 0.5, Y := (Cur.Y + Home.Y) * 0.5, Z := Max(Cur.Z, Home.Z) + 50.0}
                Face := FaceTo(Cur, Home)
                StepTo(Idx, M, Ring, Peak, Face, 0.2)
                StepTo(Idx, M, Ring, Home, ShelfRot(Idx), 0.2)
            if (Slot.WalkId = Id) then set Slot.Walking = false   # also when its model failed to appear (prop limit): it must not stay "walking" forever

    StepTo(Idx:int, M:creative_prop, Ring:creative_prop, To:vector3, Rot:rotation, Time:float)<suspends>:void =
        if (not M.IsValid[]) then return   # sold or swapped while it walked
        Turned := if (Lab := Labs[Quotient[Idx, ShelvesPerLab]], Slot := Lab.Slots[Mod[Idx, ShelvesPerLab]], Roll := Slot.Roll?) then Aim(Roll, Rot) else Rot
        sync:
            M.MoveTo(FeetAt(To), Turned, Time)
            block:
                if (Lab := Labs[Quotient[Idx, ShelvesPerLab]], Slot := Lab.Slots[Mod[Idx, ShelvesPerLab]], Roll := Slot.Roll?):
                    Ring.MoveTo(RingAt(To, IdentityRotation(), ?Sc := AuraScale(Roll)), Time)
                else:
                    Ring.MoveTo(RingAt(To, IdentityRotation()), Time)
            block:
                if (Lab := Labs[Quotient[Idx, ShelvesPerLab]], Slot := Lab.Slots[Mod[Idx, ShelvesPerLab]], Roll := Slot.Roll?):
                    MoveTag(Idx, To, Roll, Time)

    ShelfPressed(A:agent, L:int, S:int):void =
        if (P := player[A]):
            if (Own := LabOf[P], Own = L):
                if (Lab := Labs[L], Slot := Lab.Slots[S], Roll := Slot.Roll?, not Slot.Busy?):
                    if (IsJar[Roll]) then Notify(P, if (Slot.OpensIn > 0.0) then "Your jar opens in {SecsText(Slot.OpensIn)}" else "It's opening!") else OpenCard(P, L, S)
            else if (Carrying[A]):
                Notify(P, "You're already carrying one")
            else if (Lab := Labs[L], Lab.Locked?):
                Notify(P, "This lab is locked!")
            else if (Lab := Labs[L], Slot := Lab.Slots[S], Slot.Walking?):
                Notify(P, if (Slot.OpensIn <= 0.0, R := Slot.Roll?, IsJar[R]) then "Too late, it's opening!" else "It's still walking home!")
            else if (Lab := Labs[L], Slot := Lab.Slots[S], Roll := Slot.Roll?, not Slot.Busy?):
                if (Mine := Labs[LabOf[P]], not SpotFor[Mine, JarIncome(Roll) * LevelMult(Slot.Level)]) then Notify(P, "Your shelves are full and nothing there is weaker")
                else StartCarry(A, L, S, Roll)

    # ---------- stealing ----------
    StartCarry(A:agent, L:int, S:int, Roll:jar_roll):void =
        if (Lab := Labs[L], Slot := Lab.Slots[S]):
            set Slot.Roll = false
            set Slot.Busy = true
            C := carry{Roll := Roll, FromLab := L, FromShelf := S}
            if (Ring := ShelfJars[L * ShelvesPerLab + S]) then Ring.Hide()
            HideShelfTag(L * ShelvesPerLab + S)
            if (set Carrying[A] = C) {}
            RefreshDoors()
            SpeedBoost.Deactivate(A)                       # no boosting away with a stolen monster
            EndCloak(A)
            CarrySlow.Activate(A)
            if (P := player[A]) then Notify(P, "Run it home! Don't get hit")
            if (FC := A.GetFortCharacter[]):
                Cry(Roll, if (Owner := Lab.Owner?) then array{A, Owner} else array{A})
                BeamUp := TagAt(vector3{X := 0.0, Y := 0.0, Z := CarryHeight}, Roll).Z + TagLift + 50.0   # just over its name tag
                spawn{ ThiefGlow(FC, BeamUp, C.Stop) }
            if (Owner := Lab.Owner?) then Notify(Owner, "Someone is stealing your {JarLabel(Roll)}!")
            spawn{ FollowCarrier(A, C) }
            spawn{ Alarm(L, C) }

    # Heist alarm (STB-STUDY plan): the robbed lab's sign flashes THIEF! and a siren sounds there until the carry ends
    # (home, hit, dropped, left) or 12 s pass. Each lab has its own siren so two thefts at once don't share one.
    Alarm(L:int, C:carry)<suspends>:void =
        Siren := if (S := StealAlarms[L]) then S else StealAlarm
        if (Lab := Labs[L]):
            set Lab.Thieves += 1
            race:
                C.Stop.Await()
                Sleep(12.0)
                loop:
                    if (Sign := LockSigns[L]):
                        if (Siren.TeleportTo[Sign.GetTransform().Translation, IdentityRotation()]) {}
                        Siren.Play()
                        Sign.SetText(if (Who := Lab.Owner?) then LabSignMsg(Who, "!! THIEF !!") else MakeMsg("!! THIEF !!"))
                    Sleep(1.25)
                    if (Sign := LockSigns[L]) then Sign.SetText(MakeMsg("STOP THEM!"))
                    Sleep(1.25)
            set Lab.Thieves -= 1
            if (Lab.Thieves = 0, not Lab.Locked?, Sign := LockSigns[L]):
                Sign.SetText(if (Who := Lab.Owner?) then LabSignMsg(Who, "OPEN  +${Short(LabRate(Lab))}/s") else MakeMsg("EMPTY LAB"))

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
                    M.MoveTo(FeetAt(Mid), Aim(C.Roll, CarryRot(FC)), 0.15)
                    M.MoveTo(FeetAt(FC.GetTransform().Translation + vector3{X := 0.0, Y := 0.0, Z := CarryHeight}), Aim(C.Roll, CarryRot(FC)), 0.15)
                    ShowTag(Idx, C.Roll, FC.GetTransform().Translation + vector3{X := 0.0, Y := 0.0, Z := CarryHeight}, false, ?Lv := CarryLevel(C))
                    var T:float = 0.0
                    loop:
                        if (Ch := A.GetFortCharacter[], Mon := ShelfMon[Idx]?):
                            set T += 0.1
                            Above := Ch.GetTransform().Translation + vector3{X := 0.0, Y := 0.0, Z := CarryHeight + 8.0 * Sin(T * 6.0)}
                            sync:
                                Mon.MoveTo(FeetAt(Above), Aim(C.Roll, CarryRot(Ch)), 0.1)
                                MoveTag(Idx, Above, C.Roll, 0.1)
                        else:
                            Sleep(0.1)

    # A carried monster's level stays on the plinth it came from until it is delivered.
    CarryLevel(C:carry)<transacts>:int = if (Lab := Labs[C.FromLab], Slot := Lab.Slots[C.FromShelf]) then Slot.Level else 1

    EndCarry(A:agent, C:carry):void =
        C.Stop.Signal()
        CarrySlow.Deactivate(A)
        var Kept:[agent]carry = map{}
        for (K -> V : Carrying, K <> A) do set Kept = ConcatenateMaps(Kept, map{K => V})
        set Carrying = Kept
        RefreshDoors()

    # The lab whose home zone holds this agent, or -1.
    LabAt(A:agent):int =
        var Found:int = -1
        for (K -> Z : HomeZones, Found < 0, Z.IsInVolume[A]) do set Found = K
        Found

    # The victim left mid-steal: the monster is gone (it stays in the victim's save, the thief gets nothing).
    CancelCarry(A:agent, C:carry):void =
        EndCarry(A, C)
        if (Lab := Labs[C.FromLab], Slot := Lab.Slots[C.FromShelf]) then set Slot.Busy = false
        if (P := player[A]) then Notify(P, "Its owner left - the monster ran off!")

    # The monster being carried away from this shelf, if any (still the victim's until it reaches the thief's lab).
    CarriedFrom(L:int, S:int)<transacts>:?jar_roll =
        var Found:?jar_roll = false
        for (K -> C : Carrying, C.FromLab = L, C.FromShelf = S) do set Found = option{C.Roll}
        Found

    # Hit, eliminated or left while carrying: the monster drops to the floor and walks back to its plinth.
    DropCarry(A:agent):void =
        EndCloak(A)   # every hit, trap and knock-out comes through here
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
                    ShowTag(Idx, C.Roll, From, false, ?Lv := Slot.Level)   # hidden when it was grabbed
                    StartWalk(C.FromLab, C.FromShelf, From, InLab)
                else:
                    Jar.Hide()
                    HideShelfTag(Idx)
                    ClearShelfMon(Idx)
            if (P := player[A]) then Notify(P, "Dropped it!")

    HomeEntered(A:agent, L:int):void =
        if (P := player[A], Own := LabOf[P], Own = L, C := Carrying[A], Lab := Labs[L]):
            if (S := SpotFor[Lab, JarIncome(C.Roll) * LevelMult(CarryLevel(C))]):
                Idx := C.FromLab * ShelvesPerLab + C.FromShelf
                EndCarry(A, C)
                var Sold:string = ""
                if (Weak := Lab.Slots[S], Old := Weak.Roll?, Have := Cash[P]):   # full shelves: the weakest sells back
                    Back := SellValue(Old, Weak.Level)
                    if (set Cash[P] = Have + Back) then set Sold = " Sold {JarLabel(Old)} for ${Short(Back)}"
                if (Victim := Labs[C.FromLab], Slot := Victim.Slots[C.FromShelf], J := ShelfJars[Idx], Home := ShelfHome[Idx]):
                    From := MonPos(ShelfMon, Idx, J)
                    Lv := Slot.Level
                    set Slot.Level = 1
                    set Slot.Busy = false
                    J.Hide()
                    HideShelfTag(Idx)
                    ClearShelfMon(Idx)
                    if (J.TeleportTo[RingAt(Home.Translation, Home.Rotation)]) {}
                    if (VP := Victim.Owner?) then SavePlayer(VP)
                    PlaceJar(L, S, C.Roll, From, L)
                    if (Mine := Lab.Slots[S]) then set Mine.Level = Lv   # a stolen monster keeps its level
                    RefreshShelfTag(L, S)
                    Cry(C.Roll, array{P})
                Notify(P, "Stolen: {JarLabel(C.Roll)}!{Sold}")
                if (set Steals[P] = (if (N := Steals[P]) then N + 1 else 1)) {}
                QuestStep(P, 1)
                SavePlayer(P)
            else:   # filled up on the way: never leave the thief stuck carrying it
                DropCarry(A)
                Notify(P, "Your shelves are full - it ran back home")

    # ---------- money ----------
    LabRate(Lab:lab):float =
        var Total:float = 0.0
        for (Slot : Lab.Slots, J := Slot.Roll?, not IsJar[J], not Slot.Walking?) do set Total += JarIncome(J) * LevelMult(Slot.Level)
        Mult := (if (P := Lab.Owner?) then BookMult(P) else 1.0) * (if (P := Lab.Owner?, R := Rebirths[P]) then 1.0 + 0.5 * (R * 1.0) else 1.0)
        X2 := if (P := Lab.Owner?, B := Boost[P], B > 0.0) then 2.0 else 1.0
        V := if (P := Lab.Owner?, Vip[P]?) then 2.0 else 1.0
        Melt := if (EventNow = MeltIdx()) then 2.0 else 1.0
        Fr := if (P := Lab.Owner?) then 1.0 + FriendBonus * (Bank(FriendsHere, P) * 1.0) else 1.0
        Total * Mult * X2 * V * Melt * Fr

    IncomeLoop()<suspends>:void =
        loop:
            Sleep(1.0)
            FriendTick()
            for (Lab : Labs, Lab.Owner?) do set Lab.Pending += LabRate(Lab)
            for (P -> B : Boost, B > 0.0) do if (set Boost[P] = Max(0.0, B - 1.0)) {}
            WaveTick()
            for (P -> W : SpinWait, W > 0.0, set SpinWait[P] = W - 1.0):
                if (W <= 1.0) then Notify(P, "FREE SPIN ready at the Lucky Wheel!")
            Order := Ranked()
            for (Lab : Labs, P := Lab.Owner?) do UpdateHud(P, Lab, Order)
            if (Sign := SkySign?) then Sign.SetText(MakeMsg(SkyText()))
            NewBoard := BoardText()
            if (NewBoard <> LastBoard):
                set LastBoard = NewBoard
                for (Sign : BoardSigns) do Sign.SetText(MakeMsg(NewBoard))

    CollectEntered(A:agent, L:int):void =
        if (P := player[A], Own := LabOf[P], Own = L, Lab := Labs[L], Lab.Pending > 0.0, C := Cash[P]):
            Got := Lab.Pending
            if (set Cash[P] = C + Got) {}
            set Lab.Pending = 0.0
            set Lab.Offline = 0.0
            Notify(P, "+${Short(Got)}")
            Need := Max(1.0, LabRate(Lab) * QuestCollectSecs)
            if (Got >= Need) then QuestStep(P, 2)   # no stepping on/off the pad 5x in 5 s
            SavePlayer(P)

    # ---------- lock ----------
    LabDoors(L:int)<transacts>:[]barrier_device = for (List : array{Doors, Doors2}, D := List[L]) do D

    LockPressed(A:agent, L:int):void =
        Own := if (P := player[A], O := LabOf[P]) then O else -1
        Print("ML lock: lab {L} pressed by owner of lab {Own}")
        if (P := player[A], Own = L, Lab := Labs[L]):
            if (not Lab.Locked?) then spawn{ LockLab(L, P) }
            else Notify(P, "Already locked")
        else if (P := player[A]) then Notify(P, "That's not your lab")

    LockLab(L:int, P:player)<suspends>:void =
        if (Lab := Labs[L]):
            set Lab.Locked = true
            for (D : LabDoors(L)):
                D.AddToIgnoreList(P)
                D.Enable()
            RefreshDoor(L, P)
            Notify(P, "Both floors locked!")
            Rb := if (R := Rebirths[P]) then R * 1.0 else 0.0
            VipAdd := if (Vip[P]?) then 10.0 else 0.0
            Secs := if (I := Floor[LockSeconds + RebirthLockBonus * Rb + VipAdd]) then I else 60
            set Lab.LockGen += 1
            Gen := Lab.LockGen
            var Left:int = Secs
            loop:
                if (Left <= 0 or Lab.LockGen <> Gen) then break
                set Lab.LockLeft = Left
                if (Sign := LockSigns[L]) then Sign.SetText(if (Who := Lab.Owner?) then LabSignMsg(Who, "LOCKED {Left}s") else MakeMsg("LOCKED {Left}s"))
                Sleep(1.0)
                set Left -= 1
            if (Lab.LockGen = Gen):   # not cancelled by UnlockLab
                UnlockLab(L)
                if (Sign := LockSigns[L]) then Sign.SetText(if (Who := Lab.Owner?) then LabSignMsg(Who, "OPEN  +${Short(LabRate(Lab))}/s") else MakeMsg("EMPTY LAB"))
                if (Who := Lab.Owner?, Who = P) then Notify(P, "Your lab is OPEN! Step on the red lock plate to lock both floors")

    # Opens the door now and stops any running lock countdown.
    UnlockLab(L:int):void =
        if (Lab := Labs[L]):
            set Lab.LockGen += 1
            set Lab.LockLeft = 0
            for (D : LabDoors(L)):
                D.Disable()
                D.RemoveAllFromIgnoreList()
            set Lab.Locked = false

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
            creative_hud_identifier_hud_info{}, creative_hud_identifier_map_prompts{}})   # hud_info = the bottom-right weapon box: zaiyh wants it gone (said many times)

    # The HUD is a HypeHUD Widget Blueprint (design "MonsterLabHUD"); Verse only sets its fields.
    MakeHud(P:player):void =
        W := WBP_MonsterLabHUD{}
        if (set HudSaid[P] = for (I := 0..14) do "-") {}   # a new HUD: send everything once
        set W.NoticeOn = false
        set W.BossOn = false
        for (I := 0..7) do SetRow(W, I, false, false, "", "", "", "")
        FitHud(P, W)
        if (PUI := GetPlayerUI[P]):
            PUI.AddWidget(W, player_ui_slot{InputMode := ui_input_mode.None})
            if (set Huds[P] = W) {}
            ShowBar(P)

    # What each player's HUD says now. A line that didn't change isn't sent again: every one is a message to that player's device
    # and a redraw there (it was 56 a second each, almost all the same). 0-7 the leaderboard rows, 8-13 the lines, 14 the layout.
    var HudSaid:[player][]string = map{}
    Fresh(P:player, I:int, Text:string)<transacts><decides>:void =
        HudSaid[P][I] <> Text
        set HudSaid[P][I] = Text

    # Fortnite's own touch buttons cover the bottom corners and the right side, so touch players get the phone groups
    # (cash top left, item bar bottom middle). Checked every update: a player can plug in or drop a controller mid-game.
    FitHud(P:player, W:WBP_MonsterLabHUD):void =
        Touch := if (Pad := GetPlayerInput[P], Pad.PreferredInputMethod = input_method.Touch) then true else false
        if (Fresh[P, 14, if (Touch?) then "touch" else "pc"]):
            set W.PhoneOn = Touch
            set W.PcOn = (if (Touch?) then false else true)

    UpdateHud(P:player, Lab:lab, Order:[]player):void =
        if (W := Huds[P], C := Cash[P]):
            FitHud(P, W)
            CashLine := "${Short(C)}"
            if (Fresh[P, 8, CashLine]) then set W.CashText = MakeMsg(CashLine)
            Bst := if (B := Boost[P], F := Floor[B]) then F else 0
            Mins := if (Q := Quotient[Bst, 60]) then Q else 0
            Secs := if (R := Mod[Bst, 60]) then R else 0
            Clock := if (Secs < 10) then "{Mins}:0{Secs}" else "{Mins}:{Secs}"
            FrPct := FriendPercent(P)
            RateLine := "+${Short(LabRate(Lab))}/s{if (Bst > 0) then "  x2 {Clock}" else ""}{if (FrPct > 0) then "  FRIENDS +{FrPct}%" else ""}"
            if (Fresh[P, 9, RateLine]) then set W.RateText = MakeMsg(RateLine)
            PadLine := "PAD ${Short(Lab.Pending)}{if (Lab.Offline > 0.0) then "  (offline cash ${Short(Lab.Offline)})" else ""}"
            if (Fresh[P, 10, PadLine]) then set W.PadText = MakeMsg(PadLine)
            DoorLine := if (Lab.Locked?) then "LOCKED: {Lab.LockLeft}s" else "OPEN - lock plate is at the back"
            if (Fresh[P, 11, DoorLine]) then set W.DoorText = MakeMsg(DoorLine)
            Lk := if (N := Luck[P]) then N else 0
            LuckLine := "LUCK {Lk}  (Tier {LuckTier(Lk)})"
            if (Fresh[P, 12, LuckLine]) then set W.TierText = MakeMsg(LuckLine)
            EventLines := EventsText()
            if (Fresh[P, 13, EventLines]) then set W.EventsText = MakeMsg(EventLines)
            for (I := 0..7):
                if (Q := Order[I], QL := LabOf[Q], QC := Cash[Q]):
                    Rb := if (R := Rebirths[Q]) then R else 0
                    St := if (N := Steals[Q]) then N else 0
                    Me := if (Q = P) then true else false
                    Money := Short(QC)
                    if (Fresh[P, I, "{QL} {Rb} {St} {Money} {if (Me?) then "me" else ""}"]) then SetRow(W, I, true, Me, "LAB {QL + 1}", "{Rb}", "{St}", "${Money}")
                else if (Fresh[P, I, ""]):
                    SetRow(W, I, false, false, "", "", "", "")

    # Verse can't index widget fields, so one branch per leaderboard row.
    SetRow(W:WBP_MonsterLabHUD, I:int, On:logic, Me:logic, Lab:string, Reb:string, St:string, C:string):void =
        if (I = 0):
            set W.Row0On = On
            set W.Row0Me = Me
            set W.Row0Lab = MakeMsg(Lab)
            set W.Row0Reb = MakeMsg(Reb)
            set W.Row0Steals = MakeMsg(St)
            set W.Row0Cash = MakeMsg(C)
        else if (I = 1):
            set W.Row1On = On
            set W.Row1Me = Me
            set W.Row1Lab = MakeMsg(Lab)
            set W.Row1Reb = MakeMsg(Reb)
            set W.Row1Steals = MakeMsg(St)
            set W.Row1Cash = MakeMsg(C)
        else if (I = 2):
            set W.Row2On = On
            set W.Row2Me = Me
            set W.Row2Lab = MakeMsg(Lab)
            set W.Row2Reb = MakeMsg(Reb)
            set W.Row2Steals = MakeMsg(St)
            set W.Row2Cash = MakeMsg(C)
        else if (I = 3):
            set W.Row3On = On
            set W.Row3Me = Me
            set W.Row3Lab = MakeMsg(Lab)
            set W.Row3Reb = MakeMsg(Reb)
            set W.Row3Steals = MakeMsg(St)
            set W.Row3Cash = MakeMsg(C)
        else if (I = 4):
            set W.Row4On = On
            set W.Row4Me = Me
            set W.Row4Lab = MakeMsg(Lab)
            set W.Row4Reb = MakeMsg(Reb)
            set W.Row4Steals = MakeMsg(St)
            set W.Row4Cash = MakeMsg(C)
        else if (I = 5):
            set W.Row5On = On
            set W.Row5Me = Me
            set W.Row5Lab = MakeMsg(Lab)
            set W.Row5Reb = MakeMsg(Reb)
            set W.Row5Steals = MakeMsg(St)
            set W.Row5Cash = MakeMsg(C)
        else if (I = 6):
            set W.Row6On = On
            set W.Row6Me = Me
            set W.Row6Lab = MakeMsg(Lab)
            set W.Row6Reb = MakeMsg(Reb)
            set W.Row6Steals = MakeMsg(St)
            set W.Row6Cash = MakeMsg(C)
        else:
            set W.Row7On = On
            set W.Row7Me = Me
            set W.Row7Lab = MakeMsg(Lab)
            set W.Row7Reb = MakeMsg(Reb)
            set W.Row7Steals = MakeMsg(St)
            set W.Row7Cash = MakeMsg(C)

    # ---------- bottom item bar ----------
    # Fire (left click / RT / mobile fire button) while holding a bar item uses it. shortcut: relies on WeaponPrimary
    # firing for held custom items once RangedWeaponMapping is added; untested in game.
    ListenBar(P:player):void =
        if (set BarSel[P] = -1) {}
        ShowBar(P)

    ListenBarTriggers():void =
        PrevItemTrigger.PressedEvent.Subscribe(OnPrevItem)
        NextItemTrigger.PressedEvent.Subscribe(OnNextItem)
        UseItemTrigger.PressedEvent.Subscribe(OnUseItem)

    # Scroll order: SLAP (-1, out by default) -> SHOP -> SPEED -> PASSES -> HOME -> TURRET -> CLOAK -> TRAP -> SLAP.
    StepBar(A:agent, D:int):void =
        if (P := player[A]):
            Cur := if (S := BarSel[P]) then S else -1
            Next := if (M := Mod[Cur + 1 + D, 8]) then M - 1 else -1
            if (set BarSel[P] = Next) {}
            ShowBar(P)
    OnPrevItem(A:agent):void = StepBar(A, -1)
    OnNextItem(A:agent):void = StepBar(A, 1)
    # Not while a screen is open or while stunned: a click on a menu button must never spend $100K on a turret, and HOME must
    # not be a way out of a zap.
    OnUseItem(A:agent):void =
        if (P := player[A], not Stunned[P]?, NoScreen[P]):
            if (S := BarSel[P], S >= 0) then UseBarItem(P, S) else Slap(P)

    BarNames:[]string = array{"LAB STORE", "SPEED BOOST", "PASSES", "HOME", "STUN TURRET", "GHOST CLOAK", "SLIME TRAP"}
    # Name over the bar: how many are left, or that it still has to be bought.
    BarText(P:player, S:int):string =
        Name := BarNames[S] or "SLAP"
        if (S = 1, not HasSpeed[P]?) then "{Name} - buy it at the ITEM SHOP"
        else if (S = 4, not HasTurret[P]?) then "{Name} - buy it at the ITEM SHOP"
        else if (S = 5) then "{Name} x{Bank(Cloaks, P)}"
        else if (S = 6) then "{Name} x{Bank(TrapStock, P)}"
        else Name
    ShowBar(P:player):void =
        if (W := Huds[P]):
            S := if (X := BarSel[P]) then X else -1
            set W.Sel0On = (if (S = 0) then true else false)
            set W.Sel1On = (if (S = 1) then true else false)
            set W.Sel2On = (if (S = 2) then true else false)
            set W.Sel3On = (if (S = 3) then true else false)
            set W.Sel4On = SlapPicked(P)
            set W.Sel5On = (if (S = 4) then true else false)
            set W.Sel6On = (if (S = 5) then true else false)
            set W.Sel7On = (if (S = 6) then true else false)
            set W.BarNameText = MakeMsg(
                if (E := CloakEnd[P], E > 0.0) then "INVISIBLE {SecsText(E - GetSimulationElapsedTime())}"
                else BarText(P, S))
        if (G := Gloves[P]) then G.Show(GloveOut(P))

    UseBarItem(P:player, Slot:int):void =
        if (Slot = 0) then OpenLabStore(P, 0)
        else if (Slot = 1) then UseSpeed(P)
        else if (Slot = 2) then OpenLabStore(P, 3)
        else if (Slot = 3):
            if (Carrying[P]) then Notify(P, "Can't go HOME while carrying a monster - run it there!")
            else if (GoHome[P]) then Notify(P, "Back home!")
        else if (Slot = 4) then PlaceTurret(P)
        else if (Slot = 5) then UseCloak(P)
        else if (Slot = 6) then PlaceTrap(P)
        ShowBar(P)

    # ---------- V-Bucks Lab Store screen (WBP_LabStore) ----------
    # Opened only by the player (hotbar SHOP/PASSES or the stall in the hub middle). Random items: the first Buy press
    # shows that item's exact odds, the second opens Epic's purchase window (odds always seen before paying).
    OpenLabStore(P:player, Tab:int):void =
        if (NoScreen[P], PUI := GetPlayerUI[P], S := Store?, set StandOpen[P] = true, set StoreTab[P] = Tab, set StoreSel[P] = -1):
            Ic := StealTycoon.UI.Icons.T_Store_Star
            W := if (Old := StoreScreens[P]) then Old else WBP_LabStore{Icon0 := Ic, Icon1 := Ic, Icon2 := Ic, Icon3 := Ic}
            if (set StoreScreens[P] = W) {}
            FillStore(P, W, S, "")
            PUI.AddWidget(W, player_ui_slot{InputMode := ui_input_mode.All})
            spawn{ StoreLoop(P, W, S) }

    StoreAgent(A:agent):void = if (P := player[A]) then OpenLabStore(P, 0)

    FillStore(P:player, W:WBP_LabStore, S:lab_store, Msg:string):void =
        Tab := if (X := StoreTab[P]) then X else 0
        Sel := if (X := StoreSel[P]) then X else -1
        Rows := S.Rows(Tab)
        set W.TabLuckOn = logic{Tab = 0}
        set W.TabLabsOn = logic{Tab = 1}
        set W.TabPassOn = logic{Tab = 3}
        set W.TabWaveOn = logic{Tab = 4}
        Names := for (I := 0..3) do (if (R := Rows[I]) then R.Title else "")
        Infos := for (I := 0..3) do (if (R := Rows[I]) then StoreInfo(P, Tab, I, R) else "")
        Prices := for (I := 0..3) do (if (R := Rows[I]) then "{R.VBucks} V-Bucks" else "")
        set W.Item0Show = logic{Rows.Length > 0}
        set W.Item1Show = logic{Rows.Length > 1}
        set W.Item2Show = logic{Rows.Length > 2}
        set W.Item3Show = logic{Rows.Length > 3}
        set W.Item0Name = MakeMsg(Names[0] or "")
        set W.Item1Name = MakeMsg(Names[1] or "")
        set W.Item2Name = MakeMsg(Names[2] or "")
        set W.Item3Name = MakeMsg(Names[3] or "")
        set W.Item0Info = MakeMsg(Infos[0] or "")
        set W.Item1Info = MakeMsg(Infos[1] or "")
        set W.Item2Info = MakeMsg(Infos[2] or "")
        set W.Item3Info = MakeMsg(Infos[3] or "")
        set W.Item0Price = MakeMsg(Prices[0] or "")
        set W.Item1Price = MakeMsg(Prices[1] or "")
        set W.Item2Price = MakeMsg(Prices[2] or "")
        set W.Item3Price = MakeMsg(Prices[3] or "")
        if (R := Rows[0]) then set W.Icon0 = R.Icon
        if (R := Rows[1]) then set W.Icon1 = R.Icon
        if (R := Rows[2]) then set W.Icon2 = R.Icon
        if (R := Rows[3]) then set W.Icon3 = R.Icon
        Odds := StoreOdds(P, Tab, Sel)
        set W.OddsShow = logic{Odds(1) <> ""}
        set W.OddsTitle = MakeMsg(Odds(0))
        set W.OddsText = MakeMsg(Odds(1))
        set W.RegionNote = MakeMsg(if (S.NoRandom(P)?) then "Random items aren't available for your account or region" else "")
        set W.StatusText = MakeMsg(if (Msg <> "") then Msg else "All sales are final. Items only work in Monster Lab.")

    # Second line of a row: what you have now.
    StoreInfo(P:player, Tab:int, I:int, R:store_row):string =
        if (Tab = 1, LookOf[P] = I + 1) then "In use. Press to take it off"
        else if (Tab = 1, Have := OwnedThemes[P], Have.Find[I + 1]) then "Owned. Press to use it"
        else if (Tab = 3, I = 0, Vip[P]?) then "Owned"
        else R.Info

    # (title, exact odds) for the selected row; ("", "") when nothing random is selected.
    StoreOdds(P:player, Tab:int, Sel:int):tuple(string, string) =
        Lk := if (X := Luck[P]) then X else 0
        Adds := array{1, 5, 10, 100}
        Ev := CurEvent()
        if (Tab = 0, Add := Adds[Sel]) then ("BELT ODDS", "Now > with your +{Add} Luck\n(luckiest player here + event)\n{LuckOddsText(BeltLuck() + Ev.Luck, Max(BeltLuck(), Lk + Add) + Ev.Luck)}")
        else if (Tab = 3, Sel = 3) then ("FUSION ODDS", FusionOddsText())
        else if (Tab = 4, M := WaveChoices[Sel]) then ("WAVE ODDS", "{MutName(M)} chance per belt monster, now > during the wave:\n{Pct(MutChance(M, BeltFeatured(), BeltMutBoost()))} -> {Pct(MutChance(M, array{M, Ev.Featured}, Max(Ev.MutBoost, 3.0)))}")
        else ("", "")

    # Same maths as RollLucky + PickWeighted: featured weight x10 (at least 12), Boost on every real mutation.
    MutChance(M:int, Featured:[]int, MBoost:float)<transacts>:float =
        W := for (I -> X : Mutations) do (if (Featured.Find[I]) then Max(X.Weight * 10.0, 12.0) else X.Weight)
        var Total:float = 0.0
        for (I -> X : W) do set Total += if (I > 0) then X * MBoost else X
        if (Mine := W[M], Total > 0.0) then (if (M > 0) then Mine * MBoost else Mine) * 100.0 / Total else 0.0

    StoreLoop(P:player, W:WBP_LabStore, S:lab_store)<suspends>:void =
        var Open:logic = true
        loop:
            if (not Open?) then break
            Pick := race:
                block:
                    UntilGone(P)
                    -1
                block:
                    W.CloseBtnClick.Await()
                    -1
                block:
                    W.TabLuckBtnClick.Await()
                    10
                block:
                    W.TabLabsBtnClick.Await()
                    11
                block:
                    W.TabPassBtnClick.Await()
                    13
                block:
                    W.TabWaveBtnClick.Await()
                    14
                block:
                    W.Buy0BtnClick.Await()
                    0
                block:
                    W.Buy1BtnClick.Await()
                    1
                block:
                    W.Buy2BtnClick.Await()
                    2
                block:
                    W.Buy3BtnClick.Await()
                    3
            if (Pick < 0):
                set Open = false
            else if (Pick >= 10):
                if (set StoreTab[P] = Pick - 10, set StoreSel[P] = -1) {}
                FillStore(P, W, S, "")
            else:
                Tab := if (X := StoreTab[P]) then X else 0
                Sel := if (X := StoreSel[P]) then X else -1
                if (Tab = 1, OwnsLook(P, Pick + 1)?):
                    K := if (LookOf[P] = Pick + 1) then (if (OwnsLook(P, 4)?) then 4 else 0) else Pick + 1
                    UseLook(P, K)
                    Nm := LookNames[K] or ""
                    FillStore(P, W, S, "Lab look: {Nm}")
                else if (Row := S.Rows(Tab)[Pick]):
                    if (Row.Random?, Sel <> Pick):
                        if (set StoreSel[P] = Pick) {}
                        FillStore(P, W, S, "Exact odds are shown. Press again to continue")
                    else:
                        Msg := S.Buy(P, Row)
                        FillStore(P, W, S, Msg)
        if (PUI := GetPlayerUI[P]) then PUI.RemoveWidget(W)
        if (set StandOpen[P] = false) {}

    # ---------- Rebirth Shop (zaiyh playtest 2, item 23) ----------
    # Unlocks at ShopRebirths rebirths. Three fixed offers bought with cash; the monster walks to a free plinth.
    ShopOffers:[]jar_roll = array{
        jar_roll{Rarity := 5, Mutation := 0, Species := 10},   # Mythic Mothrax
        jar_roll{Rarity := 6, Mutation := 0, Species := 13},   # Secret Voltjaw
        jar_roll{Rarity := 7, Mutation := 0, Species := 21}}   # Extraordinary Pyrowyrm

    OpenShop(A:agent):void =
        if (P := player[A]):
            R := if (X := Rebirths[P]) then X else 0
            if (R < ShopRebirths) then Notify(P, "The Rebirth Shop opens at {ShopRebirths} rebirths (you have {R})")
            else if (NoScreen[P], PUI := GetPlayerUI[P], set ShopOpen[P] = true):
                W := if (Old := Shops[P]) then Old else WBP_MonsterShop{}
                if (set Shops[P] = W) {}
                if (O0 := ShopOffers[0], O1 := ShopOffers[1], O2 := ShopOffers[2]):
                    set W.Price0 = MakeMsg("${Short(JarCost(O0))}")
                    set W.Price1 = MakeMsg("${Short(JarCost(O1))}")
                    set W.Price2 = MakeMsg("${Short(JarCost(O2))}")
                set W.MainOn = true
                set W.ConfirmOn = false
                set W.StatusText = MakeMsg("")
                PUI.AddWidget(W, player_ui_slot{InputMode := ui_input_mode.All})
                spawn{ ShopLoop(P, W) }

    # One shop visit: Buy -> confirm screen -> Confirm (pays and adds the monster) or Back; Close ends the visit.
    ShopLoop(P:player, W:WBP_MonsterShop)<suspends>:void =
        var Open:logic = true
        var Pick:int = 0
        loop:
            if (not Open?) then break
            Clicked := race:
                block:
                    UntilGone(P)
                    5
                block:
                    W.Buy0BtnClick.Await()
                    0
                block:
                    W.Buy1BtnClick.Await()
                    1
                block:
                    W.Buy2BtnClick.Await()
                    2
                block:
                    W.BackBtnClick.Await()
                    3
                block:
                    W.ConfirmBtnClick.Await()
                    4
                block:
                    W.CloseBtnClick.Await()
                    5
            if (Clicked < 3, Roll := ShopOffers[Clicked]):
                set Pick = Clicked
                set W.ConfText = MakeMsg("Buy {JarLabel(Roll)} for ${Short(JarCost(Roll))}?")
                set W.MainOn = false
                set W.ConfirmOn = true
            else if (Clicked = 3):
                set W.ConfirmOn = false
                set W.MainOn = true
            else if (Clicked = 4):
                set W.ConfirmOn = false
                set W.MainOn = true
                set W.StatusText = MakeMsg(ShopBuy(P, Pick))
            else:
                set Open = false
        if (PUI := GetPlayerUI[P]) then PUI.RemoveWidget(W)
        if (set ShopOpen[P] = false) {}

    # Beating Spiral Lord can drop a galaxy (Cosmic) monster for each fighter: a chance, Rare to Mythic, never Legendary (zaiyh,
    # playtest 5). It never pushes out a monster you own: with full plinths you get what it sells for.
    BossDropChance:float = 0.35
    BossDrop(P:player)<suspends>:void =
        Sleep(4.0)   # after the cash message
        if (P.IsActive[], GetRandomFloat(0.0, 1.0) < BossDropChance, L := LabOf[P], Lab := Labs[L]):
            T := PickWeighted(array{60.0, 25.0, 15.0}, 1.0)
            Rar := if (T = 0) then 2 else if (T = 1) then 3 else 5
            if (R := Rarities[Rar], Sp := R.Pool[GetRandomInt(0, R.Pool.Length - 1)]):
                Roll := jar_roll{Rarity := Rar, Mutation := 7, Species := Sp}
                if (S := FreeShelf[Lab], Home := ShelfHome[L * ShelvesPerLab + S]):
                    PlaceJar(L, S, Roll, Home.Translation, -1)
                    Cry(Roll, array{P})
                    Notify(P, "SPIRAL LORD DROPPED {JarLabel(Roll)}! It's in your lab", ?Secs := 5.0)
                    Milestone(P, Rar)
                    SavePlayer(P)
                else:
                    PayCash(P, SellValue(Roll, 1), "Plinths full! The {JarLabel(Roll)} Spiral Lord dropped was sold:")

    # Pays cash and puts the monster on a free plinth; returns the status line.
    ShopBuy(P:player, Pick:int):string =
        if (Roll := ShopOffers[Pick], L := LabOf[P], Lab := Labs[L]):
            Cost := JarCost(Roll)
            C := if (X := Cash[P]) then X else 0.0
            if (C < Cost) then "Need ${Short(Cost)}"
            else if (S := FreeShelf[Lab], Home := ShelfHome[L * ShelvesPerLab + S], set Cash[P] = C - Cost):
                PlaceJar(L, S, Roll, Home.Translation, -1)
                Notify(P, "Bought {JarLabel(Roll)}! It's in your lab")
                Milestone(P, Roll.Rarity)
                SavePlayer(P)
                "Bought {JarLabel(Roll)}!"
            else "Your plinths are full - sell one first"
        else "No lab yet"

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

    # A notice too long for its line breaks at the space nearest the middle.
    Fold(T:string):string =
        var Cut:int = -1
        for (I -> C : T, C = ' ', Cut < 0 or Abs(I * 2 - T.Length) < Abs(Cut * 2 - T.Length)) do set Cut = I
        if (T.Length > 46, A := T.Slice[0, Cut], B := T.Slice[Cut + 1]) then "{A}\n{B}" else T

    Notify(P:player, Line:string, ?Secs:float = 2.0):void =
        Text := Fold(Line)
        if (set Notices[P] = Text) {}
        if (W := Huds[P]):
            set W.NoticeText = MakeMsg(Text)
            set W.NoticeOn = true
        spawn{ ClearNotice(P, Text, Secs) }

    ClearNotice(P:player, Text:string, Secs:float)<suspends>:void =
        Sleep(Max(Secs, Text.Length * 0.06))   # long enough to read
        if (Now := Notices[P], Now = Text, set Notices[P] = ""):
            if (W := Huds[P]) then set W.NoticeOn = false

    SavePlayer(P:player):void =
        if (P.IsActive[], L := LabOf[P], Lab := Labs[L], C := Cash[P], R := Rebirths[P]):
            Jars := for (S -> Slot : Lab.Slots):
                if (J := (if (Held := Slot.Roll?) then option{Held} else CarriedFrom(L, S))?) then J.Title * 1000000000 + J.Trait * 10000000 + (SpeciesOf(J) + 1) * 10000 + J.Rarity * 100 + J.Mutation else -1
            Tr := if (W := Tiers[P]) then W else 1
            Lk := if (N := Luck[P]) then N else 0
            Bs := if (N := BestRarity[P]) then N else -1
            Bo := if (N := Boost[P]) then N else 0.0
            Lvs := for (Slot : Lab.Slots) do Slot.Level
            Fd := if (F := BookFound[P]) then F else array{}
            if (set Saves[P] = lab_save{Cash := C, Rebirths := R, Jars := Jars, Tier := Tr, Luck := Lk, Best := Bs, Boost := Bo, Levels := Lvs, Found := Fd, SavedAt := GetSecondsSinceEpoch(),
                PaidLevels := Bank(PaidLevels, P), FuseUses := Bank(FuseUses, P), Look := Bank(LookOf, P),
                Pending := Lab.Pending, SpinLeft := (if (W := SpinWait[P]) then W else 0.0), SpinsTaken := Bank(FreeSpinsTaken, P),
                LoginDay := Bank(LoginDays, P), Streak := Bank(Streaks, P),
                QuestDay := Bank(QuestDay, P), QuestProg := (if (Q := QuestProg[P]) then Q else array{}), Traps := Bank(TrapStock, P) + TrapsOut(P),
                Redeemed := (if (Rd := Redeemed[P]) then Rd else array{}),
                Steals := Bank(Steals, P), SpinPrize := (if (K := SpinPrize[P]) then K else -1),
                QueuedWaves := (for (Q : WaveQueue, Q.Who = P) do Q.M),
                Hands := (if (Hs := OwnedHands[P]) then Hs else array{}), Hand := Bank(HandOn, P), Cloaks := Bank(Cloaks, P),
                HasSpeed := (if (HasSpeed[P]?) then true else false), HasTurret := (if (HasTurret[P]?) then true else false),
                MusicOff := (if (MusicOff[P]?) then true else false), SfxOff := (if (SfxOff[P]?) then true else false), FriendsIn := (if (FriendsIn[P]?) then true else false)}) {}

    # Open labs show their owner's live income on the front sign (locked labs show the countdown instead).
    SignLoop()<suspends>:void =
        loop:
            Sleep(3.0)
            for (L -> Lab : Labs, Who := Lab.Owner?, not Lab.Locked?, Lab.Thieves = 0, Sign := LockSigns[L]):
                Sign.SetText(LabSignMsg(Who, "OPEN  +${Short(LabRate(Lab))}/s"))

    # Offline cash, like Steal a Brainrot's (frames studied 2026-12-22): your monsters keep earning while you're away, it waits on
    # your collect pad, and the pad line says how much of it is offline cash until you collect. OfflineShare of your normal income
    # (levels, rebirths, book; VIP adds its x2 in SetVip; no x2 boost), for at most OfflineMaxHours. Nobody can steal from you while
    # you're away: your lab isn't in any server.
    OfflineEarnings(P:player, Lab:lab, Away:float):void =
        Secs := Min(Away, OfflineMaxHours * 3600.0)
        if (Secs >= 60.0):
            var Base:float = 0.0
            for (Slot : Lab.Slots, J := Slot.Roll?, not IsJar[J]) do set Base += JarIncome(J) * LevelMult(Slot.Level)
            Rb := if (R := Rebirths[P]) then 1.0 + 0.5 * (R * 1.0) else 1.0
            set Lab.Offline = Base * Rb * BookMult(P) * OfflineShare * Secs
            set Lab.Pending += Lab.Offline
            if (Lab.Offline > 0.0) then spawn{ OfflineNote(P, Lab, Away) }

    # After the loading screen and the store's own notices, long enough to read.
    OfflineNote(P:player, Lab:lab, Away:float)<suspends>:void =
        Sleep(4.0)
        H := Floor[Away / 3600.0] or 0
        M := Floor[Away / 60.0 - H * 60.0] or 0
        if (Lab.Owner? = P, Lab.Offline > 0.0):
            Notify(P, "WELCOME BACK! Away {if (H > 0) then "{H}h " else ""}{M}m: +${Short(Lab.Offline)} offline cash on your pad", ?Secs := 6.0)

    # 7-day login calendar (zaiyh 2026-12-25; it was the cash-only daily streak): the first join of a UTC day gives that day's reward.
    # A missed day starts again at day 1; after day 7 a new week starts. 1 cash, 2 x2 money 30 min, 3 Rare jar, 4 bigger cash,
    # 5 x2 money 1 hour, 6 Epic jar, 7 the Day 7 Legendary jar (1 in 10 it opens like a Secret jar, CalJarSecret in jar_roll.verse).
    # On the test schedule every rejoin counts as the next day, so all seven can be played in one session.
    CalendarNames:[]string = array{"CASH", "x2 MONEY for 30 MIN", "a RARE JAR", "BIG CASH", "x2 MONEY for 1 HOUR", "an EPIC JAR", "the LEGENDARY JAR"}
    DailyStreak(P:player, L:int, Save:lab_save):void =
        Today := if (D := Floor[GetSecondsSinceEpoch() / 86400.0]) then D else 0
        Test := if (MeltdownTestAt >= 0.0, Save.LoginDay > 0) then true else false
        Streak := if (Test?) then Save.Streak + 1 else if (Save.LoginDay = Today) then Save.Streak else if (Save.LoginDay = Today - 1) then Save.Streak + 1 else 1
        if (set LoginDays[P] = Today, set Streaks[P] = Streak) {}
        if (Test? or Save.LoginDay <> Today, Lab := Labs[L]):
            Day := (Mod[Streak - 1, 7] or 0) + 1
            # given now, so leaving before the message can't lose it; only the message waits
            Got := if (Day = 2 or Day = 5) then CalendarBoost(P, if (Day = 2) then 1800.0 else 3600.0)
                else if (Day = 3 or Day = 6 or Day = 7) then CalendarJar(P, L, Day)
                else CalendarCash(Lab, Day)
            spawn{ StreakNote(P, Day, Got) }

    CalendarCash(Lab:lab, Day:int):string =
        Pay := (StreakCash + LabRate(Lab) * 60.0 * StreakMinutes) * (Day * 1.0)
        set Lab.Pending += Pay
        "+${Short(Pay)} on your collect pad"

    CalendarBoost(P:player, Secs:float):string =
        Have := if (B := Boost[P]) then B else 0.0
        if (set Boost[P] = Have + Secs) {}
        "x2 MONEY for {if (F := Floor[Secs / 60.0]) then F else 0} min"

    # A free plinth gets the jar. Full lab: it opens at once and its monster takes the weakest one's plinth if it earns more (the old
    # one is paid back like a sale), else it is sold: the same rule as a belt buy, so a better monster is never lost.
    CalendarJar(P:player, L:int, Day:int):string =
        Rar := if (Day = 3) then 2 else if (Day = 6) then 3 else 4   # Rare, Epic, Legendary
        Jar := jar_roll{Rarity := Rar, Mutation := 0, Species := (if (Day = 7) then CalJarSpecies else JarSpecies)}
        if (Lab := Labs[L], S := FreeShelf[Lab], Home := ShelfHome[L * ShelvesPerLab + S]):
            PlaceJar(L, S, Jar, Home.Translation, -1)
            "{JarName(Jar)} on your plinth, it opens soon"
        else:
            New := OpenRoll(Rar, ?Lucky := (if (Day = 7) then true else false))
            C := if (X := Cash[P]) then X else 0.0
            if (Lab := Labs[L], S := WeakestShelf[Lab], Slot := Lab.Slots[S], Old := Slot.Roll?, JarIncome(New) > JarIncome(Old) * LevelMult(Slot.Level) * 1.2, Home := ShelfHome[L * ShelvesPerLab + S]):
                Back := SellValue(Old, Slot.Level)
                if (set Cash[P] = C + Back) {}
                PlaceJar(L, S, New, Home.Translation, -1)
                Milestone(P, New.Rarity)
                "your jar had {JarLabel(New)}! It replaced {JarLabel(Old)}, sold for ${Short(Back)}"
            else:
                Back := SellValue(New, 1)
                if (set Cash[P] = C + Back) {}
                "plinths full, your jar's {JarLabel(New)} was sold for ${Short(Back)}"

    StreakNote(P:player, Day:int, Got:string)<suspends>:void =
        Sleep(10.5)   # after the offline cash notice
        Name := CalendarNames[Day] or "more"   # tomorrow's
        Notify(P, "DAY {Day} OF 7: {Got}. {if (Day = 7) then "A new week starts tomorrow" else "Tomorrow: {Name}"}", ?Secs := 6.0)

    # ---------- daily quests ----------
    QuestNames:[]string = array{"Buy", "Steal", "Collect"}
    DayNow():int = if (D := Floor[GetSecondsSinceEpoch() / 86400.0]) then D else 0

    QuestReset(P:player):void =
        D := DayNow()
        if (not (QuestDay[P] = D), set QuestDay[P] = D, set QuestProg[P] = for (G : QuestGoals) do 0) {}
        if (Q := QuestProg[P], Q.Length <> QuestGoals.Length, set QuestProg[P] = for (G : QuestGoals) do 0) {}

    QuestStep(P:player, Q:int):void =
        QuestReset(P)
        if (Prog := QuestProg[P], N := Prog[Q], Goal := QuestGoals[Q], N < Goal):
            New := for (I -> V : Prog) do (if (I = Q) then N + 1 else V)
            if (set QuestProg[P] = New) {}
            if (N + 1 = Goal):
                Rate := if (L := LabOf[P], Lab := Labs[L]) then LabRate(Lab) else 0.0
                Pay := QuestCash + Rate * 60.0 * QuestMinutes
                if (C := Cash[P], set Cash[P] = C + Pay) {}
                Name := if (X := QuestNames[Q]) then X else "Quest"
                Unfinished := for (I -> V : New, G := QuestGoals[I], V < G) do I
                AllDone := logic{Unfinished.Length = 0}
                spawn{ QuestNote(P, "DAILY QUEST DONE: {Name} {Goal}! +${Short(Pay)}", AllDone) }

    QuestNote(P:player, Text:string, AllDone:logic)<suspends>:void =
        Sleep(2.2)   # after the Bought / Stolen / + notice
        Notify(P, Text)
        if (AllDone?):
            Sleep(2.2)
            AddBoost(P, QuestBonusBoost, "all daily quests done")
            SavePlayer(P)

    QuestLine(P:player):string =
        Prog := if (Q := QuestProg[P]) then Q else array{}
        Parts := for (I -> G : QuestGoals, Name := QuestNames[I]) do "{Name} {if (V := Prog[I]) then Min(V, G) else 0}/{G}"
        # 4 lines x ~45 chars fit the 650x136 StatsText box (26 px font)
        var Out:string = "Quests:"
        for (T : Parts) do set Out += "  {T}"
        Out

    # ---------- traps ----------
    TrapsOut(P:player)<transacts>:int = (for (T : PlacedTraps, T.Owner = P) do T).Length

    # Puts one down at your feet: anywhere on the map except inside someone else's lab or on the spot where they come back.
    PlaceTrap(P:player):void =
        if (FC := P.GetFortCharacter[], FC.IsActive[]):
            At := FC.GetTransform().Translation
            Mine := if (L := LabOf[P]) then L else -1
            Theirs := for (L := 0..Doors.Length - 1, L <> Mine, Inside(L, At)? or FlatGap(At, HomeSpot(L)) < 250.0) do L
            if (Bank(TrapStock, P) <= 0) then Notify(P, "No traps left. Buy more at the ITEM SHOP")
            else if (Carrying[P]) then Notify(P, "Can't set a trap while carrying a monster")
            else if (TrapsOut(P) >= TrapMax) then Notify(P, "You already have {TrapMax} traps out")
            else if (not FC.IsOnGround[]) then Notify(P, "Stand on the ground to set a trap")
            else if (Theirs.Length > 0) then Notify(P, "You can't set traps in someone else's lab")
            else:
                Spot := vector3{X := At.X, Y := At.Y, Z := TrapHeight(At.Z)}
                Print("ML trap: body at {At.Z}, trap at {Spot.Z}")
                Result := SpawnProp(TrapProp, transform{Translation := Spot, Rotation := IdentityRotation(), Scale := vector3{X := 1.0, Y := 1.0, Z := 1.0}})
                if (Pr := Result(0)?, N := TrapStock[P], set TrapStock[P] = N - 1):
                    set PlacedTraps += array{placed_trap{Prop := Pr, Owner := P, At := Spot}}
                    Notify(P, "TRAP SET! Anyone else who steps on it is stunned ({TrapsOut(P)}/{TrapMax} out)")
                else Notify(P, "The trap didn't set, try again")

    HomeSpot(L:int)<transacts>:vector3 = if (Sp := Spawners[L]) then Sp.GetTransform().Translation else vector3{}

    # Left the game: their traps go. SavePlayer already counted them, so they're back in hand next time.
    ClearTraps(P:player):void =
        for (T : PlacedTraps, T.Owner = P) do T.Prop.Dispose()
        set PlacedTraps = for (T : PlacedTraps, T.Owner <> P) do T

    TrapLoop()<suspends>:void =
        loop:
            Sleep(0.15)
            All := if (PlacedTraps.Length > 0) then Spots() else array{}
            for (T : PlacedTraps):
                Hit := for (Who : All, P := Who(0), Pos := Who(1), P <> T.Owner, FlatGap(Pos, T.At) < 95.0, Abs(Pos.Z - T.At.Z) < 160.0,
                            not Welcome(T.Owner, P)?, not Stunned[P]?, FC := P.GetFortCharacter[], FC.IsActive[]) do P
                if (P := Hit[0]) then SpringTrap(T, P)

    SpringTrap(T:placed_trap, P:player):void =
        set PlacedTraps = for (X : PlacedTraps, X <> T) do X
        T.Prop.Dispose()
        TrapStun.Activate(P)
        Line := if (Carrying[P]) then "TRAPPED! You dropped the monster" else "TRAPPED!"
        DropCarry(P)   # says "Dropped it!" itself, so our line goes after it
        Notify(P, Line)
        spawn{ SlapSplat(P, FromVector3(T.At + vector3{X := 0.0, Y := 0.0, Z := 60.0})) }
        Notify(T.Owner, "Your trap caught someone!")
        SavePlayer(T.Owner)

    # ---------- Item Shop screen (WBP_ItemShop, item_shop.verse) ----------
    OpenItems(A:agent):void =
        if (P := player[A], NoScreen[P], PUI := GetPlayerUI[P], set StandOpen[P] = true):
            W := if (Old := ItemScreens[P]) then Old else WBP_ItemShop{}
            if (set ItemScreens[P] = W) {}
            FillItems(P, W, "")
            PUI.AddWidget(W, player_ui_slot{InputMode := ui_input_mode.All})
            spawn{ ItemsLoop(P, W) }

    OwnsHand(P:player, Id:int)<transacts>:logic = if (Id = 0 or (Hs := OwnedHands[P], Hs.Find[Id])) then true else false

    ItemInfo(P:player, I:int):string =
        Row := ItemRows[I] or item_row{Name := "", Price := 0.0}
        Have := if (I = 7) then Bank(Cloaks, P) else if (I = 8) then Bank(TrapStock, P) else 0
        if (I <= 4, Bank(HandOn, P) = I) then "IN USE"
        else if (I <= 4, OwnsHand(P, I)?) then "Yours"
        else if (I = 5, HasSpeed[P]?) then "Yours"
        else if (I = 6, HasTurret[P]?) then "Yours"
        else if (Row.PerUse?) then "${Short(Row.Price)} per use\nYou have {Have}"
        else "${Short(Row.Price)}\nYours to keep"

    FillItems(P:player, W:WBP_ItemShop, Msg:string):void =
        On := Bank(HandOn, P)
        set W.Item0On = logic{On = 0}
        set W.Item1On = logic{On = 1}
        set W.Item2On = logic{On = 2}
        set W.Item3On = logic{On = 3}
        set W.Item4On = logic{On = 4}
        set W.Item0Info = MakeMsg(ItemInfo(P, 0))
        set W.Item1Info = MakeMsg(ItemInfo(P, 1))
        set W.Item2Info = MakeMsg(ItemInfo(P, 2))
        set W.Item3Info = MakeMsg(ItemInfo(P, 3))
        set W.Item4Info = MakeMsg(ItemInfo(P, 4))
        set W.Item5Info = MakeMsg(ItemInfo(P, 5))
        set W.Item6Info = MakeMsg(ItemInfo(P, 6))
        set W.Item7Info = MakeMsg(ItemInfo(P, 7))
        set W.Item8Info = MakeMsg(ItemInfo(P, 8))
        set W.StatusText = MakeMsg(if (Msg <> "") then Msg else "Pricier hands slap harder. Pick your items on the bar at the bottom, then press Fire (phone: the fist button).")

    ItemsLoop(P:player, W:WBP_ItemShop)<suspends>:void =
        var Open:logic = true
        loop:
            if (not Open?) then break
            Pick := race:
                block:
                    UntilGone(P)
                    -1
                block:
                    W.CloseBtnClick.Await()
                    -1
                block:
                    W.Item0BtnClick.Await()
                    0
                block:
                    W.Item1BtnClick.Await()
                    1
                block:
                    W.Item2BtnClick.Await()
                    2
                block:
                    W.Item3BtnClick.Await()
                    3
                block:
                    W.Item4BtnClick.Await()
                    4
                block:
                    W.Item5BtnClick.Await()
                    5
                block:
                    W.Item6BtnClick.Await()
                    6
                block:
                    W.Item7BtnClick.Await()
                    7
                block:
                    W.Item8BtnClick.Await()
                    8
            if (Pick < 0) then set Open = false else FillItems(P, W, PickItem(P, Pick))
        if (PUI := GetPlayerUI[P]) then PUI.RemoveWidget(W)
        if (set StandOpen[P] = false) {}
        ShowBar(P)

    # A card was pressed: use a hand you own, or buy. Returns the line for the bottom of the screen.
    PickItem(P:player, I:int):string =
        if (Row := ItemRows[I], C := Cash[P]):
            Own := if (I <= 4) then OwnsHand(P, I) else if (I = 5, HasSpeed[P]?) then true else if (I = 6, HasTurret[P]?) then true else false
            if (Own?, I <= 4):
                UseHand(P, I)
                "{Row.Name} is on!"
            else if (Own?) then "{Row.Name} is already yours"
            else if (C < Row.Price) then "{Row.Name} costs ${Short(Row.Price)}, you have ${Short(C)}"
            else if (set Cash[P] = C - Row.Price):
                if (I <= 4):
                    Had := if (Hs := OwnedHands[P]) then Hs else array{}
                    if (set OwnedHands[P] = Had + array{I}) {}
                    UseHand(P, I)
                else if (I = 5, set HasSpeed[P] = true) {}
                else if (I = 6, set HasTurret[P] = true) {}
                else if (I = 7, set Cloaks[P] = Bank(Cloaks, P) + 1) {}
                else if (I = 8, set TrapStock[P] = Bank(TrapStock, P) + 1) {}
                SavePlayer(P)
                "You bought: {Row.Name}!"
            else ""
        else ""

    UseHand(P:player, Id:int):void =
        if (set HandOn[P] = Id) {}
        if (G := Gloves[P]) then G.Wear(Id)
        SavePlayer(P)

    # ---------- code keypad ----------
    # One press on the stand opens a number pad on the screen (zaiyh, playtest 5).
    OpenKeypad(A:agent):void =
        if (P := player[A], NoScreen[P], PUI := GetPlayerUI[P], set StandOpen[P] = true):
            W := WBP_Keypad{}
            PUI.AddWidget(W, player_ui_slot{InputMode := ui_input_mode.All})
            spawn{ KeypadLoop(P, W) }

    KeypadLoop(P:player, W:WBP_Keypad)<suspends>:void =
        var Typed:[]int = array{}
        var Msg:string = "Type a 4 digit code"
        loop:
            set W.CodeText = MakeMsg(CodeShown(Typed))
            set W.StatusText = MakeMsg(Msg)
            Pick := race:
                block:
                    UntilGone(P)
                    -1
                block:
                    W.CloseBtnClick.Await()
                    -1
                block:
                    W.DelBtnClick.Await()
                    10
                block:
                    W.EnterBtnClick.Await()
                    11
                block:
                    W.Key0BtnClick.Await()
                    0
                block:
                    W.Key1BtnClick.Await()
                    1
                block:
                    W.Key2BtnClick.Await()
                    2
                block:
                    W.Key3BtnClick.Await()
                    3
                block:
                    W.Key4BtnClick.Await()
                    4
                block:
                    W.Key5BtnClick.Await()
                    5
                block:
                    W.Key6BtnClick.Await()
                    6
                block:
                    W.Key7BtnClick.Await()
                    7
                block:
                    W.Key8BtnClick.Await()
                    8
                block:
                    W.Key9BtnClick.Await()
                    9
            if (Pick < 0) then break
            if (Pick = 10):
                set Typed = Typed.Slice[0, Typed.Length - 1] or array{}
            else if (Pick = 11):
                set Msg = if (Typed.Length = 4) then TryCode(P, CodeNum(Typed)) else "A code has 4 digits"
                set Typed = array{}
            else if (Typed.Length < 4):
                set Typed += array{Pick}
        if (PUI := GetPlayerUI[P]) then PUI.RemoveWidget(W)
        if (set StandOpen[P] = false) {}

    CodeShown(Ds:[]int):string =
        var Out:string = ""
        for (I := 0..3) do set Out = "{Out}{if (D := Ds[I]) then "{D}" else "_"}{if (I < 3) then "  " else ""}"
        Out
    CodeText(Ds:[]int):string = if (A := Ds[0], B := Ds[1], C := Ds[2], D := Ds[3]) then "{A} {B} {C} {D}" else "0 0 0 0"
    CodeNum(Ds:[]int):int = if (A := Ds[0], B := Ds[1], C := Ds[2], D := Ds[3]) then A * 1000 + B * 100 + C * 10 + D else 0

    TryCode(P:player, N:int):string =
        Done := if (R := Redeemed[P]) then R else array{}
        Wait := if (X := SpinWait[P]) then X else 0.0
        Hits := for (C : CodeList, C.Num = N) do C
        if (C := Hits[0]):
            if (Done.Find[N]) then "You already used code {CodeText(Digits(N))}"
            else if (C.Kind = 2, Wait <= 0.0) then "Use your free spin first!"   # nothing to skip: keep the code for later
            else if (set Redeemed[P] = Done + array{N}):
                What := GiveCode(P, C)
                SavePlayer(P)
                "CORRECT! {What}"
            else "Try again"
        else "Wrong code {CodeText(Digits(N))}"

    GiveCode(P:player, C:code_info):string =
        if (C.Kind = 1):
            GiveLuck(P, C.N, "CODE")
            "+{C.N} LUCK"
        else if (C.Kind = 2):
            if (set SpinWait[P] = 0.0) then Notify(P, "CODE: free spin ready at the Lucky Wheel!")
            "FREE SPIN ready"
        else if (C.Kind = 3):
            AddFuseUses(P, C.N)
            "+{C.N} FREE FUSION"
        else:
            Pay := C.N * 1.0
            if (Have := Cash[P], set Cash[P] = Have + Pay) then Notify(P, "CODE: +${Short(Pay)}!")
            "+${Short(Pay)}"

    Digits(N:int):[]int =
        if (A := Quotient[N, 1000], B := Mod[Quotient[N, 100], 10], C := Mod[Quotient[N, 10], 10], D := Mod[N, 10]) then array{A, B, C, D} else array{0, 0, 0, 0}

    SaveLoop()<suspends>:void =
        loop:
            Sleep(10.0)   # a player who leaves can't be saved any more: this is the most a leave can lose
            for (P -> L : LabOf):
                SavePlayer(P)
                Sleep(0.0)   # one player per server step, not all 8 at once
