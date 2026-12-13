"""Phone clip for zaiyh: our recorded test shots (left) beside the Old Souls clip each one copies (right), HEVC.
usage: python library/test/side_by_side.py <frames_dir> <cuts.txt> <out.mp4>
Pairs: shot code -> os_clips file (out/ref/os_clips/index.md). Each Old Souls clip loops to fill our shot's length."""
import glob, os, subprocess, sys, tempfile
import imageio_ffmpeg
from PIL import Image, ImageDraw, ImageFont

PAIR = {"W1": "044_establishing_with_people", "T1": "087_walk_through_a_door", "T2": "119_porthole_walk",
        "P1": "049_full_figure_exterior", "O1": "010_two-shot_dialogue", "O2": "052_waist-up_emotion",
        "P4": "029_full_figure_in_set_action", "W2": "000_establishing_interior", "J1": "091_office_dialogue",
        "J2": "091_office_dialogue", "J3": "014_close-up_peak", "P2": "102_seated_reaction", "P5": "136_crying_close-up_peak", "P3": "052_waist-up_emotion"}
NAME = {"W": "establishing wide", "T": "travel with walker", "P": "low push-in + foreground", "O": "over the shoulder", "J": "jump-cut push"}
FF = imageio_ffmpeg.get_ffmpeg_exe()
W, H = 540, 960

def main(frames, cuts, out):
    fs = sorted(glob.glob(os.path.join(frames, "[0-9][0-9][0-9][0-9].jpg")))
    starts = [(l.split()[0], int(l.split()[1])) for l in open(cuts, encoding="utf-8-sig") if l.strip()]
    tmp = tempfile.mkdtemp()
    osf = {}
    for code, clip in PAIR.items():
        if clip in osf: continue
        d = os.path.join(tmp, clip); os.makedirs(d)
        subprocess.run([FF, "-v", "error", "-i", f"out/ref/os_clips/{clip}.mp4", "-vf", f"scale={W}:{H}:flags=lanczos", os.path.join(d, "%04d.png")], check=True)
        osf[clip] = sorted(glob.glob(os.path.join(d, "*.png")))
    try: font = ImageFont.truetype("arialbd.ttf", 24)
    except OSError: font = ImageFont.load_default()
    od = os.path.join(tmp, "out"); os.makedirs(od)
    for k, (code, f0) in enumerate(starts):
        f1 = starts[k + 1][1] if k + 1 < len(starts) else len(fs)
        clip = osf[PAIR[code]]
        for j, i in enumerate(range(f0, f1)):
            a = Image.open(fs[i]).convert("RGB").resize((W, H), Image.LANCZOS)
            b = Image.open(clip[j % len(clip)]).convert("RGB")
            im = Image.new("RGB", (2 * W, H)); im.paste(a, (0, 0)); im.paste(b, (W, 0))
            dr = ImageDraw.Draw(im)
            for x, txt in ((10, f"OURS  {code}  {NAME[code[0]]}"), (W + 10, f"OLD SOULS  {PAIR[code][:3]}")):
                dr.text((x, 10), txt, font=font, fill="white", stroke_width=3, stroke_fill="black")
            im.save(os.path.join(od, f"{i:04d}.png"))
    subprocess.run([FF, "-v", "error", "-y", "-framerate", "30", "-i", os.path.join(od, "%04d.png"), "-c:v", "libx265", "-crf", "26",
                    "-preset", "medium", "-tag:v", "hvc1", "-pix_fmt", "yuv420p", "-movflags", "+faststart", out], check=True)
    print(out, os.path.getsize(out) // 1024, "KB", len(fs) / 30, "s")

if __name__ == "__main__":
    main(*sys.argv[1:4])
