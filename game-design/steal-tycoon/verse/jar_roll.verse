# Monster Lab: what the belts roll next. Tables and pure roll logic.
# Tables are starting numbers from DESIGN.md (rarity) and EFFECTS-STUDY.md (mutations); tune in playtests.
# Each rarity has its own monsters (Pool = indexes into MonsterNames / the game device's MonsterAssets).
using { /Verse.org/Random }
using { /Verse.org/Simulation }

rarity_info := struct<computes>:
    Name:string
    Weight:float      # main belt chance (parts of ~100). 2026-12-22: Legendary and up far rarer here, they come from the Star Side
    Star:float        # Star Side chance (parts of 100)
    Cost:float
    Income:float      # $/s
    Scale:float       # monster size vs Common (RARITY-STUDY.md)
    Ring:logic        # glowing tier disc underneath (Epic and up)
    Pool:[]int        # which monsters can roll at this rarity

mutation_info := struct<computes>:
    Name:string       # matches the material M_Mut_<Name>; "" = none
    Weight:float
    Mult:float        # income multiplier

Rarities:[]rarity_info = array:
    rarity_info{Name := "Common",    Weight := 60.0, Star := 25.0,  Cost := 25.0,      Income := 2.0,     Scale := 1.0,  Ring := false, Pool := array{4, 2, 12, 24, 25, 26, 27, 49}}
    rarity_info{Name := "Uncommon",  Weight := 26.0, Star := 25.0,  Cost := 250.0,     Income := 8.0,     Scale := 1.0,  Ring := false, Pool := array{11, 3, 28, 29, 30, 31, 50}}
    rarity_info{Name := "Rare",      Weight := 11.0, Star := 22.0,  Cost := 2500.0,    Income := 40.0,    Scale := 1.1,  Ring := false, Pool := array{9, 0, 32, 33, 34, 51}}
    rarity_info{Name := "Epic",      Weight := 2.6, Star := 15.0,   Cost := 25000.0,   Income := 250.0,   Scale := 1.2,  Ring := true,  Pool := array{5, 6, 38, 39, 40}}
    rarity_info{Name := "Legendary", Weight := 0.35, Star := 9.0,   Cost := 250000.0,  Income := 1500.0,  Scale := 1.35, Ring := true,  Pool := array{14, 8, 35, 36, 37, 52}}
    rarity_info{Name := "Mythic",    Weight := 0.04, Star := 3.0,  Cost := 2500000.0, Income := 9000.0,  Scale := 1.5,  Ring := true,  Pool := array{7, 10, 41, 42, 43, 54}}
    rarity_info{Name := "Secret",    Weight := 0.008, Star := 0.7,  Cost := 15000000.0, Income := 60000.0, Scale := 1.8,  Ring := true,  Pool := array{1, 13, 44, 45, 46, 47, 53}}
    # Appended 2026-12-19 (save stores the index: only ever append). Rarer than Secret; luck helps them most.
    rarity_info{Name := "Extraordinary", Weight := 0.002, Star := 0.25, Cost := 25000000.0, Income := 400000.0, Scale := 2.0, Ring := true, Pool := array{15, 16, 20, 21, 22, 23}}
    rarity_info{Name := "???",       Weight := 0.0005, Star := 0.05, Cost := 500000000.0, Income := 2500000.0, Scale := 2.2, Ring := true, Pool := array{19, 17, 18}}

# Same order as the game device's MonsterAssets (PB_Mon_<Name>).
MonsterNames:[]string = array{"Bootcrab", "Brainstalker", "Coatrat", "Fungo", "Gloop", "Gogtoad", "Grinbat", "Hexhound", "Kraklaw", "Lampgrub", "Mothrax", "Pogoblin", "Stitchy", "Voltjaw", "Wraplet", "Cogwraith", "Flaskmaw", "Voidling", "Hydragoo", "Spiralord", "Hexeye", "Pyrowyrm", "Fangrave", "Howlgrim",
    "Beakerbug", "Sludgepup", "Boltmouse", "Petriblob", "Syringler", "Coilsnake", "Moldmunch", "Gaugeowl",
    "Vatgator", "Clonekin", "Magnetmaw", "Reactor Rex", "Hazbrute", "Plasmaray",
    "Chompvine", "Shockfin", "Scalpede", "Vialwidow", "Shardhulk", "Dreadlure", "Plaguebeak", "Rustreaper", "Cryotitan", "Valerie",   # batch 3, 2026-12-22
    "Yetling",   # DEEP FREEZE only, 2026-12-23
    "Gutterling", "Crickneck", "Lockergeist", "Gravelynx", "Hollowsuit", "Blinkless"}   # the scary ones, 2026-12-23

# Monsters of one event (event_info.Guest). No Pool holds them, so Fusion, wheels and Mystery Jars never make one, and a Monster Book
# page is complete without them.
EventOnly:[]int = array{48}
GuestRarity:int = 4   # Legendary
GuestShare:float = 0.5   # of the event's Legendaries. Only the monster changes, never the rarity: the odds the store shows stay exact

# Degrees to turn each model so its face looks straight ahead (same order; measured from five-angle pictures 2026-12-22).
MonsterYaw:[]float = array{30.0, -12.0, -10.0, 8.0, 0.0, 0.0, -6.0, 0.0, 5.0, -30.0, 0.0, 6.0, -6.0, 18.0, -12.0, 22.0,
    5.0, 0.0, -6.0, 18.0, 0.0, -18.0, 12.0, 12.0, -6.0, -12.0, -30.0, 0.0, -6.0, 0.0, -12.0, -6.0,
    -12.0, 6.0, 8.0, 6.0, 18.0, 6.0, 0.0, -12.0, 0.0, -12.0, 18.0, -6.0, 0.0, 0.0, 0.0, 0.0, 0.0,
    0.0, 0.0, 0.0, 0.0, 0.0, 0.0}
# Height in cm of each monster's prop at rarity scale 1 (same order as MonsterNames), measured from the PB_Mon_ props in UEFN.
# Trait effects are built for a 120 cm monster and scaled by Height / 120 so crowns sit on the head (2026-12-20).
MonsterHeights:[]float = array{69.0, 149.0, 149.0, 142.0, 149.0, 96.0, 91.0, 90.0, 108.0, 83.0, 78.0, 149.0, 150.0, 146.0, 97.0, 150.0, 139.0, 138.0, 135.0, 150.0, 138.0, 133.0, 149.0, 150.0, 114.0, 141.0, 112.0, 95.0, 85.0, 130.0, 149.0, 149.0, 117.0, 149.0, 115.0, 92.0, 141.0, 74.0,
    100.0, 85.0, 82.0, 96.0, 126.0, 102.0, 116.0, 114.0, 124.0, 150.0, 143.0,
    62.0, 57.0, 149.0, 73.0, 149.0, 91.0}

# About 1 jar in 6 is mutated. Prism is the old "Rainbow x10".
# Order = save format (jars store the index): only ever append. About half of belt monsters are variants (zaiyh 2026-12-19: 1 in 3 still felt rare).
Mutations:[]mutation_info = array:
    mutation_info{Name := "",        Weight := 35.0, Mult := 1.0}
    mutation_info{Name := "Radiant", Weight := 9.0,  Mult := 2.0}    # gold
    mutation_info{Name := "Toxic",   Weight := 6.0,  Mult := 2.5}
    mutation_info{Name := "Frozen",  Weight := 6.0,  Mult := 2.5}
    mutation_info{Name := "Molten",  Weight := 4.0,  Mult := 3.0}    # lava
    mutation_info{Name := "Shadow",  Weight := 3.0,  Mult := 3.0}
    mutation_info{Name := "Ghost",   Weight := 1.5,  Mult := 4.0}
    mutation_info{Name := "Cosmic",  Weight := 0.8,  Mult := 5.0}
    mutation_info{Name := "Glitch",  Weight := 0.4,  Mult := 6.0}
    mutation_info{Name := "Prism",   Weight := 0.2,  Mult := 10.0}
    mutation_info{Name := "Candy",   Weight := 3.0,  Mult := 3.0}
    mutation_info{Name := "Diamond", Weight := 1.5,  Mult := 4.0}
    mutation_info{Name := "Crimson", Weight := 0.0,  Mult := 5.0}    # Blood Moon only

# Traits (zaiyh 2026-12-20) stack on top of a mutation. They only come off the Star Side belt (RollStar); the main belt never
# has them. Order = save format (index stored): only ever append. Chance = the % a Star Side spawn has each trait.
trait_info := struct<computes>:
    Name:string       # "" = none
    Chance:float      # base %, before luck
    Mult:float

Traits:[]trait_info = array:
    trait_info{Name := "",            Chance := 0.0, Mult := 1.0}
    trait_info{Name := "Crowned",     Chance := 4.0, Mult := 1.5}
    trait_info{Name := "Sparkly",     Chance := 3.0, Mult := 2.0}
    trait_info{Name := "Bubbling",    Chance := 3.0, Mult := 2.0}
    trait_info{Name := "Haunted",     Chance := 2.0, Mult := 2.5}
    trait_info{Name := "Electrified", Chance := 2.0, Mult := 2.5}
    trait_info{Name := "Burning",     Chance := 1.5, Mult := 3.0}
    trait_info{Name := "Starry",      Chance := 1.0, Mult := 3.0}
    trait_info{Name := "Giant",       Chance := 0.5, Mult := 4.0}
    trait_info{Name := "Demon",       Chance := 0.02, Mult := 5.0}   # ~0.1% of Star Side spawns; mostly from the DEMON NIGHT event (zaiyh 2026-12-20)

# Titles (zaiyh 2026-12-22, "4 titles: Destroyer, Demon, Angel, Omnipotent"): a rank on top of the top ranks, shown in its own colour
# under the monster's name like Steal the Brainrot's. It costs more and earns more. Order = save format: only ever append.
title_info := struct<computes>:
    Name:string       # "" = none
    Chance:float      # % of Secret, Extraordinary and ??? monsters
    Mult:float        # income
    CostMult:float

Titles:[]title_info = array:
    title_info{Name := "",           Chance := 60.0, Mult := 1.0, CostMult := 1.0}
    title_info{Name := "DESTROYER",  Chance := 18.0, Mult := 1.5, CostMult := 1.4}
    title_info{Name := "DEMON",      Chance := 12.0, Mult := 2.0, CostMult := 1.8}
    title_info{Name := "ANGEL",      Chance := 7.0,  Mult := 3.0, CostMult := 2.5}
    title_info{Name := "OMNIPOTENT", Chance := 3.0,  Mult := 5.0, CostMult := 4.0}

TitleFrom:int = 6   # Secret and rarer
RollTitle(Rarity:int):int = if (Rarity < TitleFrom) then 0 else PickWeighted(for (T : Titles) do T.Chance, 1.0)

# Trait weights after luck: trait i's chance grows by (1 + Luck/400)^i, so luck helps Giant/Demon most
# (luck 100: Demon x7.5, Crowned x1.25). Index 0 is never picked: every Star Side spawn has a trait.
TraitWeights(Luck:int)<transacts>:[]float =
    F := 1.0 + Luck * 1.0 / 400.0
    for (I -> T : Traits) do T.Chance * Pow(F, I * 1.0)

# Index into a weighted list; Boost multiplies every weight after the first (events like Gold Rush).
PickWeighted(Weights:[]float, Boost:float):int =
    var Total:float = 0.0
    for (I -> W : Weights) do set Total += if (I > 0) then W * Boost else W
    var Left:float = GetRandomFloat(0.0, Total)
    var Picked:int = Weights.Length - 1
    var Done:logic = false
    for (I -> W : Weights, not Done?):
        set Left -= if (I > 0) then W * Boost else W
        if (Left <= 0.0):
            set Picked = I
            set Done = true
    Picked

jar_roll := struct:
    Rarity:int
    Mutation:int
    Species:int = -1  # index into MonsterNames; -1 = first of the rarity's pool
    Trait:int = 0     # index into Traits; 0 = none (main belt)
    Title:int = 0     # index into Titles; 0 = none

RollJar(RareBoost:float, MutationBoost:float):jar_roll =
    Rar := PickWeighted(for (R : Rarities) do R.Weight, RareBoost)
    Sp := if (R := Rarities[Rar], N := R.Pool.Length, N > 0, S := R.Pool[GetRandomInt(0, N - 1)]) then S else -1
    jar_roll{Rarity := Rar, Mutation := PickWeighted(for (M : Mutations) do M.Weight, MutationBoost), Species := Sp}

# Luck: rarity i's weight grows by LuckPull^i, so luck helps the rarest tiers most. LuckPull climbs from 1 toward 2 and never
# reaches it (luck 100: 1.2, 400: 1.5), so no amount of luck or event turns the main belt into a stream of Legendaries.
# Main belt Legendary and up: 0.4% at luck 0, ~0.9% at luck 100. Star Side: 13% and ~21%. Checked by uefn/odds_check.py.
LuckPull(Luck:int)<transacts>:float = 1.0 + Luck * 1.0 / (Luck * 1.0 + 400.0)
RarityWeights(Luck:int, Star:logic)<transacts>:[]float =
    F := LuckPull(Luck)
    for (I -> R : Rarities) do (if (Star?) then R.Star else R.Weight) * Pow(F, I * 1.0)

# MutBoost multiplies every real mutation's weight; Featured (an event's mutation, -1 = none) gets x10, at least 12.
RollLucky(Luck:int, MutBoost:float, Featured:int, ?Featured2:int = -1, ?Star:logic = false):jar_roll =
    Rar := PickWeighted(RarityWeights(Luck, Star), 1.0)
    Sp := if (R := Rarities[Rar], N := R.Pool.Length, N > 0, S := R.Pool[GetRandomInt(0, N - 1)]) then S else -1
    MutW := for (I -> M : Mutations) do (if (I = Featured or I = Featured2) then Max(M.Weight * 10.0, 12.0) else M.Weight)
    jar_roll{Rarity := Rar, Mutation := PickWeighted(MutW, MutBoost), Species := Sp, Title := RollTitle(Rar)}

# Star Side: a normal lucky roll plus a trait (PickWeighted with Boost 0 never picks index 0 = none).
# FeaturedTrait > 0 (an event like DEMON NIGHT): that trait's weight x95, so Demon goes from ~0.1% to ~10% of Star Side spawns (zaiyh: about 1 in 10).
RollStar(Luck:int, MutBoost:float, Featured:int, ?FeaturedTrait:int = 0, ?Featured2:int = -1):jar_roll =
    J := RollLucky(Luck, MutBoost, Featured, ?Featured2 := Featured2, ?Star := true)
    W := for (I -> X : TraitWeights(Luck)) do (if (I = FeaturedTrait, I > 0) then X * 95.0 else X)
    T := Max(1, PickWeighted(W, 1.0))
    jar_roll{Rarity := J.Rarity, Mutation := J.Mutation, Species := J.Species, Trait := T, Title := J.Title}

# ---------- Mystery Jar (zaiyh 2026-12-23) ----------
# A jar is a roll whose species is JarSpecies, so it rides the belt, walks home, gets stolen and is saved like a monster. It earns
# nothing and opens on its plinth (OpenJar in monster_lab_game.verse). Its rarity is the least it can hold.
# The odds never use Luck: Luck is sold for V-Bucks, and paid luck may not improve a random prize (Epic's monetization guidelines).
JarSpecies:int = 900      # not in MonsterNames, so the Monster Book never asks for one. Saved: never change it.
JarTiers:[]float = array{0.0, 0.0, 30.0, 30.0, 22.0, 12.0, 5.0, 1.0, 0.0}   # which rarity of jar comes out (parts of 100), same order as Rarities
JarUp:float = 0.12        # chance the monster is one rarity better than its jar, and again for each step after that
JarPrice:float = 3.0      # times the rarity's own price. Fairness check: uefn/odds_check.py
# The 7-day login calendar's day-7 jar (zaiyh 2026-12-25): a Legendary jar that opens like a Secret jar 1 time in 10. Free and never on
# the belt. It is a jar in every other way (IsJar). Saved: never change the number.
CalJarSpecies:int = 901
CalJarSecret:float = 0.1
IsJar(J:jar_roll)<decides><transacts>:void = J.Species = JarSpecies or J.Species = CalJarSpecies
RollJarTier():jar_roll = jar_roll{Rarity := PickWeighted(JarTiers, 1.0), Mutation := 0, Species := JarSpecies}

# What comes out: a normal star monster's mutation and trait at luck 0.
OpenRoll(JarRarity:int, ?Lucky:logic = false):jar_roll =
    var Rar:int = if (Lucky?, GetRandomFloat(0.0, 1.0) < CalJarSecret) then Max(JarRarity, 6) else JarRarity   # 6 = Secret
    loop:
        if (Rar < Rarities.Length - 1, GetRandomFloat(0.0, 1.0) < JarUp) then set Rar += 1 else break
    J := RollStar(0, 1.0, -1)
    Sp := if (R := Rarities[Rar], S := R.Pool[GetRandomInt(0, R.Pool.Length - 1)]) then S else -1
    jar_roll{Rarity := Rar, Mutation := J.Mutation, Species := Sp, Trait := J.Trait, Title := RollTitle(Rar)}

# The monster this roll shows (falls back to the rarity's first monster for old saves).
SpeciesOf(J:jar_roll)<transacts>:int =
    if (J.Species >= 0) then J.Species
    else if (R := Rarities[J.Rarity], S := R.Pool[0]) then S
    else 0

# For a Mystery Jar: the least its monster will earn, so full shelves can compare it. LabRate skips jars.
JarIncome(J:jar_roll)<transacts>:float =
    Tm := if (T := Traits[J.Trait]) then T.Mult else 1.0
    Ti := if (T := Titles[J.Title]) then T.Mult else 1.0
    if (R := Rarities[J.Rarity], M := Mutations[J.Mutation]) then R.Income * M.Mult * Tm * Ti else 0.0

TitleName(J:jar_roll):string = if (T := Titles[J.Title]) then T.Name else ""

# "OMNIPOTENT Frozen Secret Valerie"; JarName is the same without the title.
JarLabel(J:jar_roll):string = if (J.Title > 0) then "{TitleName(J)} {JarName(J)}" else JarName(J)

# For signs with one line for the name: a long one leaves out the rarity word (the sign's color shows it).
ShortName(J:jar_roll):string =
    Full := JarName(J)
    if (Full.Length > 28, not IsJar[J], M := Mutations[J.Mutation], T := Traits[J.Trait], N := MonsterNames[SpeciesOf(J)]):
        "{T.Name}{if (T.Name <> "") then " " else ""}{M.Name}{if (M.Name <> "") then " " else ""}{N}"
    else Full

JarName(J:jar_roll):string =
    if (J.Species = CalJarSpecies, R := Rarities[J.Rarity]) then "Day 7 {R.Name} Jar"
    else if (IsJar[J], R := Rarities[J.Rarity]) then "{R.Name} Mystery Jar"
    else if (R := Rarities[J.Rarity], M := Mutations[J.Mutation]):
        Mon := if (N := MonsterNames[SpeciesOf(J)]) then N else "Monster"
        Base := if (M.Name = "") then "{R.Name} {Mon}" else "{M.Name} {R.Name} {Mon}"
        if (T := Traits[J.Trait], T.Name <> "") then "{T.Name} {Base}" else Base
    else "?"
