// The clipping check: does anything pass through anything? (added 2026-12-04, zaiyh: "cars going through cars, bikes
// going through play areas, things in the middle of a walkway").
//   npx tsx scripts/collide_check.ts projects/<name>/final.json [--allow projects/<name>/touch_ok.json] [--only id,id] [--every 4]
//     [--gl angle|swangle] [--browser <chrome path>] [--chunk 12]
// It builds every shot with the real engine (programs/collide.ts) and tests the actual meshes as oriented boxes at every
// 4th frame: actors against actors, everything against the set (houses, lamp posts, bus stop, fences), cars and bikes
// against each other. Prints one line per shot: OK, or FAIL with each pair, the frames and where.
// --allow: { "<shot id>": [["dex", "hollis"], ["dog", "set"]], "*": [...] } pairs that the story needs to touch (a hug,
// holding hands, a shadow walking into the Dark). Names match by substring of the labels printed here.
// Exit code 1 if any shot fails.
import fs from "node:fs";
import path from "node:path";
import { bundle } from "@remotion/bundler";
import { renderStill, selectComposition } from "@remotion/renderer";

const args = process.argv.slice(2);
const opt = (name: string, d?: string) => { const i = args.indexOf(name); if (i < 0) return d; const v = args[i + 1]; args.splice(i, 2); return v; };
const allowFile = opt("--allow"), onlyArg = opt("--only"), every = Number(opt("--every", "4")), gl = opt("--gl", "angle") as "angle" | "swangle";
const browser = opt("--browser"), chunk = Number(opt("--chunk", "12"));
const file = args[0];
if (!file) { console.error("usage: npx tsx scripts/collide_check.ts projects/<name>/final.json [--allow touch_ok.json] [--only a,b]"); process.exit(2); }
const data = JSON.parse(fs.readFileSync(file, "utf8"));
const shots = data.shots.shots ? data.shots : data;            // final.json ({ shots: { shots } }) or a bare shots file
const allow = allowFile && fs.existsSync(allowFile) ? JSON.parse(fs.readFileSync(allowFile, "utf8")) : {};
const ids: string[] = onlyArg ? onlyArg.split(",") : shots.shots.map((s: { id: string }) => s.id);

(async () => {
  const serveUrl = await bundle({ entryPoint: path.resolve("src/index.ts") });
  let fails = 0;
  const lines: string[] = [];
  for (let i = 0; i < ids.length; i += chunk) {
    const only = ids.slice(i, i + chunk);
    const inputProps = { program: "collide", props: { shots, only, every, allow } };
    const composition = await selectComposition({ serveUrl, id: "Collide", inputProps, browserExecutable: browser ?? null, chromiumOptions: { gl } });
    const results: any[] = [];
    await renderStill({
      serveUrl, composition, inputProps, output: path.resolve("out/.collide.png"), frame: 0, timeoutInMilliseconds: 900000,
      chromiumOptions: { gl }, browserExecutable: browser ?? null, logLevel: "error",
      onBrowserLog: (l) => { if (l.text.startsWith("COLLIDE ")) results.push(JSON.parse(l.text.slice(8))); },
    });
    for (const r of results) {
      if (r.done) continue;
      if (!r.problems.length) { lines.push(`OK    ${r.shot}`); continue; }
      fails++;
      lines.push(`FAIL  ${r.shot}`);
      for (const p of r.problems) lines.push(`        ${p.pair}  frames ${p.frames.slice(0, 8).join(",")}${p.frames.length > 8 ? "..." : ""}  ${p.detail}`);
    }
    console.log(lines.splice(0).join("\n"));
  }
  console.log(fails ? `\n${fails} shot(s) with something passing through something. Fix them, or add the pair to --allow if the story needs it.` : "\nclipping check: every shot clear");
  process.exit(fails ? 1 : 0);
})();
