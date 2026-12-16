---
title: Beast train, can it be built
tags: [game-design, beast-game]
---

# Beast train: can it be built in Fortnite?

Checked 2026-12-16 against UEFN 44.00 docs and bug reports. Nothing has been built or tested yet. zaiyh has not approved a build. Back to [[Vault/Game Design|Game Design]].

**Answer: yes on paper, with one change: the train stays still and the scenery moves past it.** Only the test below proves it.

| Part | Possible? | How, and source |
|---|---|---|
| Train that looks like it's moving | Yes, our workaround | Players riding moving props get [jitter](https://forums.unrealengine.com/t/moving-platform-using-moveto-stuttering-character/1221822) (that case was fixable), [bad jumps](https://forums.unrealengine.com/t/attach-player-to-moving-platform-does-not-retain-lateral-inertia/1328187) and [desync when attached](https://horizon.pm/blog/how-to-fix-player-location-desync-in-uefn-and-unreal-engine-multiplayer). Keep the train still; loop scenery past it |
| Different world at each stop | Yes | Worlds sit elsewhere on the map; [teleport everyone](https://dev.epicgames.com/documentation/fortnite/escape-room-11-teleporting-players-after-a-cutscene-in-unreal-editor-for-fortnite) while the doors are shut |
| Our own beast model, animated and chasing | Yes | Custom NPC with our [mesh and animations](https://dev.epicgames.com/documentation/en-us/uefn/animation-presets-in-unreal-editor-for-fortnite), plus a [Verse behavior](https://dev.epicgames.com/documentation/en-us/uefn/create-custom-npc-behavior-in-unreal-editor-for-fortnite) |
| Beast bigger at each stop | Likely, test it | A separate, larger beast per stop. Giant NPC pathfinding is not confirmed |
| Giant beast chasing the train | Yes | [Animated Mesh device](https://dev.epicgames.com/documentation/en-us/fortnite/using-animated-mesh-device-in-unreal-editor-for-fortnite) or a cinematic sequence; no pathfinding needed |
| Saving seeds and upgrades | Yes | [Verse persistence](https://dev.epicgames.com/documentation/en-us/uefn/using-persistable-data-in-verse) |
| Size | Must watch | [300 MiB publishing limit](https://dev.epicgames.com/documentation/fortnite/memory-management-in-unreal-editor-for-fortnite). Start with 3 small worlds |

## Do not use (Experimental in 44.00, so it can't be published)
- Custom OUTFITS on NPCs. Use a custom NPC mesh instead.
- Scene Graph Animation, Scene Graph Navigation.

## Proof test, plain grey blocks only
1. Still train, scenery looping past, 2 or more players aboard: smooth for 3 minutes?
2. One placeholder beast with our own mesh: does it chase and catch?
3. The same beast at 2x and 4x size: does it still move and path correctly?
4. Doors close, everyone teleports to stop 1 and back: nobody stuck or left behind?
5. Seeds still there after leaving and rejoining?
6. Memory calculation passes, and a private version code works on a second device?

Pass all six: build it. If 3 fails, the giant appears only outside the train. If 1 or 2 fails, rethink the game.
