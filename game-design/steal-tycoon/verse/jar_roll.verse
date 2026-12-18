# Monster Lab: what the Machine spits out next. Pure roll logic + a test device that logs rolls.
# Tables are starting numbers from DESIGN.md (rarity) and EFFECTS-STUDY.md (mutations); tune in playtests.
# shortcut: the visual hook-up (spawn the monster, swap to M_Mut_<name>, add the tier ring) is not here yet,
# it needs the monster entities/prefabs placed in the level first.
using { /Fortnite.com/Devices }
using { /Verse.org/Random }
using { /Verse.org/Simulation }

rarity_info := struct<computes>:
    Name:string
    Weight:float      # belt chance in %
    Cost:float
    Income:float      # $/s
    Scale:float       # monster size vs Common (RARITY-STUDY.md)
    Ring:logic        # glowing tier disc underneath (Epic and up)
    Buyable:logic

mutation_info := struct<computes>:
    Name:string       # matches the material M_Mut_<Name>; "" = none
    Weight:float
    Mult:float        # income multiplier

Rarities:[]rarity_info = array:
    rarity_info{Name := "Common",    Weight := 55.0,  Cost := 25.0,      Income := 1.0,     Scale := 1.0,  Ring := false, Buyable := true}
    rarity_info{Name := "Uncommon",  Weight := 25.0,  Cost := 250.0,     Income := 6.0,     Scale := 1.0,  Ring := false, Buyable := true}
    rarity_info{Name := "Rare",      Weight := 12.0,  Cost := 2500.0,    Income := 40.0,    Scale := 1.1,  Ring := false, Buyable := true}
    rarity_info{Name := "Epic",      Weight := 5.0,   Cost := 25000.0,   Income := 250.0,   Scale := 1.2,  Ring := true,  Buyable := true}
    rarity_info{Name := "Legendary", Weight := 2.5,   Cost := 250000.0,  Income := 1500.0,  Scale := 1.35, Ring := true,  Buyable := true}
    rarity_info{Name := "Mythic",    Weight := 0.45,  Cost := 2500000.0, Income := 9000.0,  Scale := 1.5,  Ring := true,  Buyable := true}
    rarity_info{Name := "Secret",    Weight := 0.05,  Cost := 0.0,       Income := 60000.0, Scale := 1.8,  Ring := true,  Buyable := false}

# About 1 jar in 6 is mutated. Prism is the old "Rainbow x10".
Mutations:[]mutation_info = array:
    mutation_info{Name := "",       Weight := 83.0, Mult := 1.0}
    mutation_info{Name := "Radiant", Weight := 5.0,  Mult := 2.0}
    mutation_info{Name := "Toxic",  Weight := 3.0,  Mult := 2.5}
    mutation_info{Name := "Frozen", Weight := 3.0,  Mult := 2.5}
    mutation_info{Name := "Molten", Weight := 2.0,  Mult := 3.0}
    mutation_info{Name := "Shadow", Weight := 2.0,  Mult := 3.0}
    mutation_info{Name := "Ghost",  Weight := 1.0,  Mult := 4.0}
    mutation_info{Name := "Cosmic", Weight := 0.5,  Mult := 5.0}
    mutation_info{Name := "Glitch", Weight := 0.3,  Mult := 6.0}
    mutation_info{Name := "Prism",  Weight := 0.2,  Mult := 10.0}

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

RollJar(RareBoost:float, MutationBoost:float):jar_roll =
    jar_roll{
        Rarity := PickWeighted(for (R : Rarities) do R.Weight, RareBoost)
        Mutation := PickWeighted(for (M : Mutations) do M.Weight, MutationBoost)}

JarIncome(J:jar_roll):float =
    if (R := Rarities[J.Rarity], M := Mutations[J.Mutation]) then R.Income * M.Mult else 0.0

JarLabel(J:jar_roll):string =
    if (R := Rarities[J.Rarity], M := Mutations[J.Mutation]):
        if (M.Name = "") then R.Name else "{M.Name} {R.Name}"
    else "?"

# Drop in the level, press play: logs a jar every 2 s plus a 10,000-roll tally once, so the odds can be checked in the log.
jar_roll_test_device := class(creative_device):
    OnBegin<override>()<suspends>:void =
        var RCount:[]int = for (R : Rarities) do 0
        var MCount:int = 0
        for (N := 1..10000):
            J := RollJar(1.0, 1.0)
            if (C := RCount[J.Rarity], set RCount[J.Rarity] = C + 1) {}
            if (J.Mutation > 0) then set MCount += 1
        for (I -> R : Rarities, C := RCount[I]) do Print("[JarRoll] {R.Name}: {C} / 10000 (expected {R.Weight * 100.0})")
        Print("[JarRoll] mutated: {MCount} / 10000 (expected 1700)")
        loop:
            J := RollJar(1.0, 1.0)
            Print("[JarRoll] Machine spits: {JarLabel(J)}  ${JarIncome(J)}/s")
            Sleep(2.0)
