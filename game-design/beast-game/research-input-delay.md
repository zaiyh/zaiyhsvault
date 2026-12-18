# Low input delay in UEFN: research + Beast Train audit (2026-12-18)

## What causes input delay on a Fortnite island
Input delay is the time from a button press to seeing the result. It has three parts:
1. **The player's own frame time** (GPU/CPU on their console or phone). Heavy lights, shadows, see-through effects
   and too many objects lower frame rate. Each lost frame adds delay. Epic's Spatial Profiler shows where on the map
   this happens (a heat map plus warning icons during a "Monitor Performance" playtest).
2. **The server.** Verse runs on the server at about 60 ticks a second (since v34.20; it was 30). Work done every
   tick, such as loops with `Sleep(0.0)`, per-player work or big `for` scans, makes each tick longer. When a tick runs
   long, everyone's movement and hits feel late. Verse Insights traces which functions cause a hitch.
3. **The network.** Everything the server changes for a player (moved props, widget text and images, sounds,
   teleports) is sent to that player. A flood of small updates competes with movement data. That shows up as
   rubber-banding or late hits, worst on mobile data and Wi-Fi.

What creators do: do as little as possible per tick (timers and events instead of per-frame loops, cache results),
send only what changed, keep moving props few, and test with the Spatial Profiler.

## Beast Train audit
| What | How often | Verdict |
|---|---|---|
| Beast brain (Decide, Route, Around, senses) | 10 times a second | OK. Wall checks were cut to nearby walls (lag pass 2, proven equal) |
| Player speed tracking (Track) | every frame, per player | OK, a few maths operations |
| Beast body pose (15 parts) | every frame | **Fixed:** the 14 limb moves are skipped while he is hidden 60 m under the map (laps 1–2 when nobody is near) |
| HUD (clock, hearts, seeds, bottles, noise bar, eye, hint) | 5 times a second, per player, about 15 widget calls each | **Fixed:** each part is sent only when it changes (the clock text changes once a second; the rest rarely) |
| Keep-quiet bar | 10 times a second while hiding | **Fixed:** same, only changes are sent (bar moves under half a pixel are skipped) |
| Heartbeat, growls, door, music | on events / every 2–8 s | OK |
| Seed/bottle props | spawned at stop start; a thrown bottle moves every frame for about 1 s | OK |
| Blackout lights | per stop (StopLights only) | OK |
| Prop lights | 497 shadow casters turned off; 35 doubled lamps hidden (lag passes 1–2) | OK |

## Players' own Fortnite settings (the island can't change these)
- Rendering Mode: **Performance** (PC). Epic's own competitive guide recommends it.
- NVIDIA Reflex: **On + Boost** (PC with NVIDIA).
- V-Sync **off** and motion blur **off**; use fullscreen.
- Frame rate limit: Epic says Unlimited. Other guides suggest a cap a few frames under the monitor's refresh rate.
  Set it in one place only.
- Console: the 120 FPS mode where the console and TV support it.

## Needs a playtest to measure
- **Spatial Profiler** (enable Monitor Performance in Launch Session, play every stop, save the capture): frame
  time per spot. Hospital and Ward have the most lights.
- **Verse Insights**: per-function server time for StopLoop/Decide.
- Ping and network: Fortnite's own net-debug stats (Settings > Game UI > Net Debug Stats) while chased by the beast.

## Sources
- Epic, Spatial Profiler: https://dev.epicgames.com/documentation/en-us/uefn/spatial-profiler-in-unreal-editor-for-fortnite
- Epic, Memory and optimization (Verse Insights, Timing Insights, device cost): https://dev.epicgames.com/documentation/fortnite/memory-and-optimization-in-unreal-editor-for-fortnite
- Forum, Verse tick rate 30 to 60 in v34.20: https://forums.unrealengine.com/t/60-verse-tickrate-in-v34-20-huge-change/2416075
- Forum, profiling overview video: https://forums.unrealengine.com/t/new-video-why-your-fortnite-island-runs-slowly-uefn-profiling-overview/2836143
- UEFN Central, Verse optimisation (secondary): https://uefncentral.com/blog/optimize-uefn-map-performance-memory
- Epic, Fortnite PC competitive settings 2026: https://store.epicgames.com/news/fortnite-on-pc-best-settings-for-competitive-play-in-2026
- NVIDIA, Reflex in Fortnite: https://www.nvidia.com/en-us/geforce/news/reflex-available-now-in-over-150-games/
