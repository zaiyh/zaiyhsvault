do   -- thumbnails: one big face, one object, the wall of memory jars behind (thumbs.py)
  local TH = {}
  local function dim() local L = game:GetService("Lighting"); setp(L, "ExposureCompensation", L.ExposureCompensation - 0.75) end   -- shelves go down, the lights below bring the face back
  local function near(face, x, dz, y, Pz) local b = stand("Boy", x, JP0.Position.Z + dz, 0, y); pose(b, Pz or {}); boyFace(b, face); solve(b); return b end
  function TH.A(T) -- Toby behind his own jar, scared of it
    dim(); jarAt(JP0 + V(0, 0.12, 0)); local b = near("alarm", -28.35, 0, FL + 1.2, { HU = 7, HT = -7 }); local h = b.Head.Position
    smallLight("Th1", xz(-26.4, JP0.Position.Z - 2.2, FL + 5.6), rgb(255, 236, 210), 6, 2.0); smallLight("Th2", JP0.Position + V(0, 1.2, 0), rgb(110, 150, 255), 6, 2.2)
    local e = V(60000 + 23.5, h.Y - 0.75, h.Z); return shotCam(e, e, h + V(0, -0.82, 0), h + V(0, -0.82, 0), 0, T, 0), 44
  end
  function TH.B(T) -- Mr. Dunn, pleased, over the boy's jar
    dim(); jarAt(JP0 + V(0, 0.12, 0)); local d = stand("Dunn", -28.35, JP0.Position.Z, 0, FL + 0.4); pose(d, { HU = 5, HT = 8 }); dface(d, true); solve(d); local h = d.Head.Position
    smallLight("Th1", xz(-26.4, JP0.Position.Z - 2.2, FL + 5.6), rgb(255, 236, 210), 6, 1.7); smallLight("Th2", JP0.Position + V(0, 1.2, 0), rgb(110, 150, 255), 6, 2.2)
    local e = V(60000 + 23.5, h.Y - 0.75, h.Z); return shotCam(e, e, h + V(0, -0.78, 0), h + V(0, -0.78, 0), 0, T, 0), 45
  end
  function M.thumb(n) local s, i; for _, q in S do if q.name:match("^s18 ") then s = q end end; i = math.ceil(s.t0 * FPS) + 6
    local f = s.fn; s.fn = function(t, u, d, T) return TH[n](T) end; local ok, r = pcall(M.frame, i); s.fn = f; if not ok then error(r) end; return r .. string.format(" jar %.2f %.2f %.2f", 60000 - JP0.Position.X, JP0.Position.Z, JP0.Position.Y) end
end
