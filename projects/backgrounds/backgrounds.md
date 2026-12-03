# Background pack (2026-12-03, new projects only)
Eight new sets in src/engine/sets/modern.ts, registered in src/engine/sets/index.ts:
classroom, bedroom, livingRoom, library, forestPath, beach, cityStreet, park.
Use in a shot: "set": "park", "setParams": {"night": true}. Optional params: seed, wall, floor, accent (colours).
Suggested looks: interiors INTERIOR_NEUTRAL (day) / INTERIOR_CANDLE (night); exteriors DAY_FAIR / NIGHT_MOODY.
Actors stand near the origin; the floor is kept clear about 6-7 studs around it. Past videos are untouched (existing sets unchanged).
Preview: python3 projects/backgrounds/make_bg.py, then render projects/backgrounds/bg.json. Sheet: sheet_backgrounds.jpg.
