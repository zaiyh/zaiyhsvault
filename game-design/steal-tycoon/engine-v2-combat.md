# Engine v2: combat, defence, spawns (zaiyh's direction, 2026-12-19)

## The loop this protects
- You steal monsters to make money.
- Locking your door protects you, but only for 60 s, and you have to be home on your lock pad to lock it again.
- So if you leave to steal, your lab can be stolen from. Risk versus reward.
- Combat exists to stop thieves and to stop defenders. Nobody dies.

## Lock
- Step on your lab's lock pad and the laser door turns solid red for 60 s. Other players can't pass; you can.
- A countdown over the door shows "LOCKED 0:42".
- When it runs out, the door opens. You can lock again straight away, but only by standing on the pad again.
- No other cooldown: having to be home is the cost.

## Combat (non-lethal)
- Everyone has a large health pool, so a single hit never eliminates anyone.
- When health falls to the knock threshold, Verse "knocks" the player:
  - They're stunned for 2.5 s with `PutInStasis` and drop any monster they're carrying.
  - The dropped monster flies back to its owner's lab.
  - Health resets to full.
- Every melee hit also gets a Verse knockback. The direction runs from attacker to victim plus some lift (`SetLinearVelocity`), and the strength depends on the attacker's weapon tier.
- Carrying a monster slows you, so thieves are easy to catch.

| Tier | Weapon (granted item)                                | Knockback | Stun on hit | Price |
|------|------------------------------------------------------|-----------|-------------|-------|
| 1    | Bat (ElectroBat if the granter allows it, else Creative sledge) | ~6 m      | 0.6 s       | free  |
| 2    | Sledgehammer (WID_Creative_Melee_Hammer_SledgeWrapped) | ~10 m   | 0.9 s       | $$    |
| 3    | Ninja sword (WID_Creative_Melee_Sword_Ninja)         | ~14 m     | 1.2 s       | $$$   |
| 4    | Scythe or chainsaw (power-up items)                  | ~20 m     | 1.5 s       | $$$$  |

Weapon items found in UEFN (still to confirm through an Item Granter):
- CRD_Melee sledge and ninja sword
- ElectroBat
- PowerUp Scythe C..UR
- Chainsaw

## Traps (bought in the shop, placed by the player)
- Oil slick trap: thieves slip and slow down.
- Freeze trap: freezes for 2 s.
- Bounce pad: launches the player.
- Spike trap: damage that counts toward a knock.

Trap items found: TID_Trap_Floor_OilSlick, TID_Context_Freeze_UEFN, TID_Context_BouncePad_UEFN, TID_Floor_Spikes_Athena_R_T03, TID_Trap_Floor_IceBlock_UEFN.

## Spawns
- One hidden player spawn pad in front of each lab, at the door end of the lane.
- On every spawn or respawn, Verse teleports the player to the front of their own lab, facing the door.
- Players without a lab yet spawn at the hub, then get a free lab when they join.

## Verse APIs (confirmed in the Fortnite digest, none experimental)
- fort_character: PutInStasis(stasis_args{AllowTurning, AllowFalling, AllowEmotes}), ReleaseFromStasis, SetLinearVelocity(m/s), ApplyLinearImpulse, GetHealth, SetHealth, SetVulnerability, TeleportTo, DamagedEvent(damage_result with Instigator), EliminatedEvent.

## Risk
- SetLinearVelocity and ApplyLinearImpulse say they "will not do anything if physics is disabled".
- If knockback does nothing in the playtest, the fallback is a short Verse-driven TeleportTo arc, or a movement modulator burst.
