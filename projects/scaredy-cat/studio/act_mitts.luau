local W = require(SS.Wear:Clone()) local a, b = stand("Wren", -2.6, 0, 180, "worried"), stand("Wren", 2.6, 0, 180, "worried")
R.j(a, "LA", 6, 9) R.j(a, "RA", 6, 9) R.j(b, "LA", 96, 0) R.j(b, "RA", 96, 0) task.wait() W.mittens(a, 1) W.mittens(b, 1.3)
