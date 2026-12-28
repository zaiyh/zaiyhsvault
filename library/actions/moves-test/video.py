"""out/moves/fr -> old on top, new below, labelled; normal and half speed; plus a strip of the stop, frame by frame."""
import glob, os, subprocess
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..")); O = os.path.join(R, "out", "moves"); os.chdir(O)
FF = sorted(glob.glob(os.path.expandvars(r"%LOCALAPPDATA%\Microsoft\WinGet\Packages\Gyan.FFmpeg*\**\ffmpeg.exe"), recursive=True))[-1]
run = lambda *a: subprocess.run([FF, "-v", "error", "-y", *a], check=True)
txt = lambda s, y: f"drawtext=fontfile='C\\:/Windows/Fonts/arialbd.ttf':text='{s}':x=28:y={y}:fontsize=44:fontcolor=white:box=1:boxcolor=black@0.55:boxborderw=12"
E = "-c:v libx264 -crf 16 -pix_fmt yuv420p -color_range tv -movflags +faststart".split()
run("-framerate", "30", "-i", "fr/%04d.jpg", "-vf", f"scale=1920:1038:out_range=tv,pad=1920:1080:0:21,{txt('OLD', 60)},{txt('NEW', 590)},format=yuv420p", *E, "old-top_new-bottom.mp4")
run("-i", "old-top_new-bottom.mp4", "-vf", "setpts=2*PTS", "-r", "30", *E, "old-top_new-bottom_half-speed.mp4")
run("-start_number", "78", "-framerate", "30", "-i", "fr/%04d.jpg", "-vf", "select='not(mod(n,2))',crop=720:ih:850:0,scale=300:-2,tile=8x2", "-frames:v", "1", "stop.jpg")
