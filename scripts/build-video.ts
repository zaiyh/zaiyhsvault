// Turns a story file + word timestamps into the render input for the Final composition.
//   npx tsx scripts/build-video.ts projects/<name>
// Reads   projects/<name>/story.json  (shots with word cues instead of frame counts)
//         projects/<name>/words.json  (from scripts/align.py)
//         projects/<name>/cast.json   (the characters; optional)
// Writes  projects/<name>/final.json  { shots, captions, audio }   -> render input
//         projects/<name>/sounds.json [{ t, type }]                 -> for scripts/mix_audio.py --sounds
//
// Timing rules measured on the reference:
//   - a caption switches on the frame of its word's onset and holds until the next word;
//   - a shot starts on the frame of its cue word's onset (cuts and caption switches share a frame);
//   - the audio stops dead at the end of speech and the picture holds silently for about a second.
// In story.json a shot gives `cue` (index of its first word). Inside a shot, times may be written relative to it:
//   camera key { "u": 0..1 }      -> fraction of the shot's length   (or "f": local frames, also negative for a whip-in)
//   clip       { "word": index }  -> starts on that word            (or "at": local frames)
//   face       { "word": index }  -> swaps on that word             (or "f": local frames)
// Sound:
//   shot  "sound": "hit" | "whoosh"                -> a sound on the shot's first frame
//   story "soundWords": [{ "afterWord": i, "text": "WHOOSH", "sound": "whoosh" }]
//         -> a caption that is shown but not spoken, placed in the pause after word i, with its sound.
//            A shot may start on it with "cueSound": k (index into soundWords) instead of "cue".
import fs from "node:fs";
import path from "node:path";
import { shotsFile } from "../src/schema/shots";

const dir = process.argv[2];
if (!dir) { console.error("usage: npx tsx scripts/build-video.ts projects/<name>"); process.exit(1); }
const story = JSON.parse(fs.readFileSync(path.join(dir, "story.json"), "utf8"));
// "bl" (Blender staging on shots and actors) is read by scripts/blender/ from story.json; the Remotion schema has no place for it
for (const s of story.shots) { delete s.bl; for (const a of s.actors ?? []) delete a.bl; }
const { words, speech_end } = JSON.parse(fs.readFileSync(path.join(dir, "words.json"), "utf8")) as { speech_end: number; words: { w: string; t: number; end: number }[] };
const FPS = 30, HOLD = story.endHoldFrames ?? 32; // 1.08 s of silent picture, as on the reference
// cold open (vidIQ, 2026-12-06: "frame one is a visual event, before a word is spoken"):
//   "coldOpen": { "from": "<shot id>", "at": local frame of that shot, "frames": n, "sfx": [{ type, at, gain }] }
//   shows n frames of a later shot first; the voice and everything after start n frames late (mix with --lead n/30).
const CO = story.coldOpen, LEAD: number = CO?.frames ?? 0;
const SOUNDS = ["hit", "whoosh"];
const checkWord = (i: number) => { if (!Number.isInteger(i) || i < 0 || i >= words.length) throw new Error(`word index ${i} out of range (0..${words.length - 1})`); };
const frameOf = (i: number) => { checkWord(i); return Math.round(words[i].t * FPS) + LEAD; };
const total = Math.round(speech_end * FPS) + HOLD + LEAD;

const names: string[] = story.names ?? [], caps: string[] = story.sfx ?? [];
const captionText = (spoken: string) => {
  const bare = spoken.replace(/[^\p{L}\p{N}'’-]/gu, "").replace(/’/g, "'"), low = bare.toLowerCase();
  if (caps.some((x) => x.toLowerCase() === low)) return bare.toUpperCase();
  const name = names.find((x) => x.toLowerCase() === low);
  if (name) return name;
  if (low === "i" || low.startsWith("i'")) return "I" + low.slice(1);
  return low;
};
// captions in short phrases (vidIQ, 2026-12-06: "2-4 word phrases instead of one word at a time"): up to 3 words and
// 14 letters, broken after punctuation and at pauses over 0.25 s; a phrase shows whole from its first word's frame
const captions: { w: string; f: number }[] = [];
let phrase: string[] = [], phraseF = 0;
words.forEach((w, i) => {
  const c = captionText(w.w);
  if (!c) return;
  if (!phrase.length) phraseF = frameOf(i);
  phrase.push(c);
  const next = words[i + 1], text = phrase.join(" ");
  const glue = /^(a|an|the|and|to|in|of|on|at|my|his|her|with|into|up|i)$/i.test(c) && phrase.length < 4; // never end on "the", "a"...
  const brk = !next || /[.,!?;:…"]$/.test(w.w) || next.t - w.end > 0.25 || (!glue && phrase.length >= 3) || (text + " " + captionText(next.w)).length > 14; // 14 letters fill 1080 px
  if (brk) { captions.push({ w: text, f: phraseF }); phrase = []; }
});
if (captions.length && captions[0].f > LEAD) captions[0].f = Math.min(captions[0].f, LEAD + 2); // nothing blank at the start (a cold open stays clean)

// caption-only sound words sit in the pause after a spoken word
const sounds: { t: number; type: string; dur?: number; gain?: number }[] = [];
const soundFrames: number[] = (story.soundWords ?? []).map((s: { afterWord: number; text: string; sound?: string }, k: number) => {
  checkWord(s.afterWord);
  const next = s.afterWord + 1 < words.length ? words[s.afterWord + 1].t : speech_end, gap = next - words[s.afterWord].end;
  if (gap < 0.5) console.warn(`soundWords[${k}] "${s.text}": the pause after word ${s.afterWord} is only ${gap.toFixed(2)} s; the reference left about 1 s. Ask the narrator for a longer pause there.`);
  const t = words[s.afterWord].end + Math.min(0.15, Math.max(0, gap * 0.25)), f = Math.round(t * FPS) + LEAD;
  captions.push({ w: s.text.toUpperCase(), f });
  if (s.sound) { if (!SOUNDS.includes(s.sound)) throw new Error(`soundWords[${k}]: unknown sound "${s.sound}". Known: ${SOUNDS.join(", ")}`); sounds.push({ t: f / FPS, type: s.sound }); }
  return f;
});
captions.sort((a, b) => a.f - b.f);

const starts: number[] = story.shots.map((s: { id: string; cue?: number; cueSound?: number }, i: number) => {
  if (i === 0) return LEAD;
  if (s.cueSound !== undefined) { if (soundFrames[s.cueSound] === undefined) throw new Error(`shot ${s.id}: cueSound ${s.cueSound} is not in soundWords`); return soundFrames[s.cueSound]; }
  if (s.cue === undefined) throw new Error(`shot ${s.id}: needs "cue" (a word index) or "cueSound"`);
  return frameOf(s.cue);
});
starts.forEach((f, i) => { if (i && f <= starts[i - 1]) throw new Error(`shot ${story.shots[i].id}: starts at frame ${f}, not after the previous shot (frame ${starts[i - 1]}). Cues must increase.`); });

const shots = story.shots.map((s: any, i: number) => {
  const start = starts[i], frames = (i + 1 < starts.length ? starts[i + 1] : total) - start;
  if (frames < 3) throw new Error(`shot ${s.id}: only ${frames} frames long`);
  const local = (w: number) => frameOf(w) - start;
  const { cue, cueSound, sound, ...rest } = s;
  if (sound) { if (!SOUNDS.includes(sound)) throw new Error(`shot ${s.id}: unknown sound "${sound}". Known: ${SOUNDS.join(", ")}`); sounds.push({ t: start / FPS, type: sound }); }
  // recorded sounds: "sfx": [{ type, word | at (local frames), dur: seconds | "shot" (a looped background layer), gain: dB, lead: seconds }]
  // lead = start that many seconds BEFORE the named frame (a riser as long as its lead ends exactly on the cut)
  for (const x of (rest.sfx ?? []) as any[]) {
    // "bed": the music level changes from this frame: { type: "bed", level: dB (-99 = off), fade: seconds }
    if (x.type === "bed") { sounds.push({ t: (start + Math.max(0, x.word !== undefined ? local(x.word) : (x.at ?? 0))) / FPS, type: "bed", level: x.level ?? 0, fade: x.fade ?? 0.02 } as any); continue; }
    if (!SOUNDS.includes(x.type) && !fs.existsSync(path.join("sfx", `${x.type}.wav`))) throw new Error(`shot ${s.id}: sound "${x.type}" is not built in and sfx/${x.type}.wav does not exist (run scripts/sfx_fetch.py)`);
    const f0 = Math.max(0, x.word !== undefined ? local(x.word) : (x.at ?? 0));
    const dur = x.dur === "shot" ? (frames - f0) / FPS : x.dur;
    sounds.push({ t: Math.max(0, (start + f0) / FPS - (x.lead ?? 0)), type: x.type, ...(dur ? { dur } : {}), ...(x.gain ? { gain: x.gain } : {}), ...(x.duck ? { duck: x.duck } : {}) });
  }
  delete rest.sfx;
  return {
    ...rest, frames,
    actors: (s.actors ?? []).map((a0: any) => {
      const { to, talk, path, ...a } = a0;
      // "talk": true = every word of the shot, or [firstWord, lastWord]; the mouth moves from each word's start to its end
      let talkOut: number[][] | undefined;
      if (talk) {
        const w0 = Array.isArray(talk) ? talk[0] : 0, w1 = Array.isArray(talk) ? talk[1] : words.length - 1;
        talkOut = [];
        for (let w = Math.max(0, w0); w <= Math.min(words.length - 1, w1); w++) {
          const f0 = frameOf(w) - start, f1 = Math.round(words[w].end * FPS) + LEAD - start;
          if (f1 > 0 && f0 < frames) talkOut.push([Math.max(0, f0), Math.min(frames, Math.max(f0 + 3, f1))]);
        }
      }
      // "to": [x, z] = walk there over the whole shot; "path": [{ u | f | word, pos }] for anything else
      const pathOut = path ? path.map((k: any) => ({ f: k.word !== undefined ? local(k.word) : k.u !== undefined ? Math.round(k.u * (frames - 1)) : k.f, pos: k.pos }))
        : to ? [{ f: 0, pos: a.pos }, { f: frames - 1, pos: to }] : undefined;
      return {
      ...a, ...(talkOut?.length ? { talk: talkOut } : {}), ...(pathOut ? { path: pathOut } : {}),
      clips: a.clips?.map((c: any) => ({ clip: c.clip, at: c.word !== undefined ? local(c.word) : c.at })),
      faces: a.faces?.map((f: any) => ({ v: f.v, f: f.word !== undefined ? local(f.word) : f.f })),
    }; }),
    camera: { ...s.camera, keys: s.camera.keys.map((k: any) => { const { u, ...r } = k; return u !== undefined ? { ...r, f: Math.round(u * (frames - 1)) } : k; }) },
  };
});
if (CO) {
  const src = shots.find((s: any) => s.id === CO.from || s.id.replace(/^\d+_/, "") === CO.from);
  if (!src) throw new Error(`coldOpen.from: no shot "${CO.from}"`);
  const at = CO.at ?? 0, sh = (f: number) => f - at;   // the copy's frame 0 is the source shot's frame `at`
  const copy = JSON.parse(JSON.stringify(src));
  copy.id = "00_coldopen_" + src.id; copy.frames = LEAD;
  copy.camera.keys = copy.camera.keys.map((k: any) => ({ ...k, f: sh(k.f) }));
  for (const a of copy.actors) {
    a.clips = a.clips?.map((c: any) => ({ ...c, at: sh(c.at) }));
    a.faces = a.faces?.map((f: any) => ({ ...f, f: sh(f.f) }));
    a.path = a.path?.map((k: any) => ({ ...k, f: sh(k.f) }));
    a.talk = a.talk?.map(([x, y]: number[]) => [sh(x), sh(y)]).filter(([, y]: number[]) => y > 0);
  }
  shots.unshift(copy);
  for (const x of CO.sfx ?? []) sounds.push({ t: (x.at ?? 0) / FPS, type: x.type, ...(x.gain ? { gain: x.gain } : {}), ...(x.duck ? { duck: x.duck } : {}) });
}
const castPath = path.join(dir, "cast.json");
const castRaw = fs.existsSync(castPath) ? JSON.parse(fs.readFileSync(castPath, "utf8")) : undefined;
// a Blender-only cast (Roblox hair meshes, catalog clothing, no old-engine hair style) is read by scripts/blender/, not by Remotion
const cast = castRaw && Object.values(castRaw).some((c: any) => !c.hair?.style) ? undefined : castRaw;
// 1080x1920 (9:16) full-screen Shorts by default (zaiyh, 2026-12-06, after final-circle); supersample 1.5 as approved
const file = shotsFile.parse({ fps: FPS, width: story.width ?? 1080, height: story.height ?? 1920, shots, cast });
for (const s of file.shots) for (const a of s.actors) if (cast && !cast[a.character]) throw new Error(`shot ${s.id}: character "${a.character}" is not in cast.json (${Object.keys(cast).join(", ")})`);
fs.writeFileSync(path.join(dir, "final.json"), JSON.stringify({ shots: file, captions, audio: story.audio, scale: 1.5 }, null, 1));
sounds.sort((a, b) => a.t - b.t);
fs.writeFileSync(path.join(dir, "sounds.json"), JSON.stringify(sounds, null, 1));
const lens = shots.map((s: any) => s.frames / FPS);
console.log(`${shots.length} shots, ${captions.length} captions, ${sounds.length} sounds, ${total} frames (${(total / FPS).toFixed(2)} s); shot lengths ${lens.map((x: number) => x.toFixed(2)).join(", ")} s; mean ${(lens.reduce((a: number, b: number) => a + b, 0) / lens.length).toFixed(2)} s`);
