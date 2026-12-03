# Object pack (2026-12-03): food, cars, bicycles
Source: src/engine/props/objects.ts (new); src/schema/shots.ts and src/engine/programs/reel.ts (held "item" prop).
Food (17): burger, fries, hotdog, pizza, pizzaSlice, donut, cake, cupcake, iceCream, taco, sushi, noodles, pancakes, sandwich, watermelon, milkshake, apple. Plus a "table" (top at 2.8; color2 = checked tablecloth).
Cars (10): sedan, hatchback, sportsCar, pickup, suv, taxi, police, van, schoolBus, iceCreamTruck. "lights": true turns on headlights, tail lights, taxi sign, police bar.
Bikes (6): bike, bmx, cruiser (basket), kidsBike (training wheels), tandem, tricycle.
Place: "vfx": [{"type": "objects", "items": [{"kind": "taxi", "pos": [x, y, z], "yaw": deg, "scale": 1, "color": "#..", "keys": [{"f": 0, "pos": [x, z]}, {"f": 60, "pos": [x2, z2]}]}]}]
Moving items face their direction of travel and roll their wheels. Food on a table: y = 2.85.
Hold: actor "prop": "item", "item": {"kind": "iceCream", "color": "#9ad8a0"} (kept upright in the right hand).
Preview: python3 projects/objects/make_objects.py, render projects/objects/objects.json.
