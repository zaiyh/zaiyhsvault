# Renders a project's whole video in the Blender engine, then puts the captions and the mix on it.
#   powershell -File scripts/blender/render_all.ps1 -Name liars-blue [-Scale 100] [-Samples 16] [-Shots 01_hook,02_town] [-Keep]
# 1. scripts/blender/render_video.py once per set (frames -> public/blender/<name>/<frame>.jpg, logs -> out/logs/rv_*.log)
# 2. projects/<name>/blender_final.json (frames, captions and audio from final.json)
# 3. Remotion BlenderFinal -> out/<name>_blender.mp4; the frames are deleted afterwards unless -Keep (they take ~1.5 GB)
#   -Sets: the project's Blender sets ("classroom hatch" = the classroom set's hatch view); default: liars-blue's
param([Parameter(Mandatory)][string]$Name, [int]$Scale = 100, [int]$Samples = 16, [string]$Shots = "", [switch]$Keep,
      [string[]]$Sets = @("parlour", "classroom", "classroom hatch", "townSquare", "mayorOffice"))
$ErrorActionPreference = "Continue"   # Blender and npx print warnings on stderr; failures are checked from the logs below
$root = Resolve-Path "$PSScriptRoot/../.."; Set-Location $root
$blender = "C:\Users\isaia\Downloads\roblox short soundtrack\blender\blender-5.3.1-windows-x64\blender.exe"
$proj = "projects/$Name"; $frames = "public/blender/$Name"
New-Item -ItemType Directory -Force $frames, out/logs | Out-Null
& .venv/Scripts/python scripts/roblox/make_cast_faces.py $proj *> out/logs/cast_faces.log   # every character's own faces
$env:RV_SAMPLES = "$Samples"; $env:RV_ONLY = $Shots; $env:RV_STILLS = ""
$t0 = Get-Date
foreach ($s in $Sets) {
  $env:SET_LIGHT = ""; if ($s -match '^(.+)@(\w+)$') { $s = $matches[1]; $env:SET_LIGHT = $matches[2] }   # "snow_square@sunrise": the shots with bl.light sunrise
  $p = $s.Split(" "); $log = "out/logs/rv_$($p -join '_').log"
  Write-Host "rendering $s ..."
  & $blender -b -P scripts/blender/render_video.py -- $frames $Scale $proj @p *> $log
  # EEVEE prints harmless "Error: Shadow buffer full" lines; only a Python traceback or a missing summary is a failure
  $bad = Select-String $log -Pattern "Traceback" -Context 0, 6 | Select-Object -First 1
  if ($bad -or -not (Select-String $log -Pattern "render_video:" -Quiet)) { $bad; throw "Blender failed on $s, see $log" }
  Select-String $log -Pattern "render_video:" | ForEach-Object { $_.Line }
}
Write-Host ("frames done in {0:N0} min" -f ((Get-Date) - $t0).TotalMinutes)

& .venv/Scripts/python -I -c @"
import json, os
f = json.load(open('$proj/final.json')); n = sum(s['frames'] for s in f['shots']['shots'])
have = len([x for x in os.listdir('$frames') if x.endswith('.jpg')])
json.dump({'frames': 'blender/$Name', 'count': n, 'captions': f['captions'], 'audio': f.get('audio')}, open('$proj/blender_final.json', 'w'))
print(f'{have} of {n} frames rendered')
"@
if ($Shots) { Write-Host "only some shots were rendered (-Shots): not encoding the whole video"; exit 0 }
npx remotion render src/index.ts BlenderFinal "out/${Name}_blender.mp4" "--props=$proj/blender_final.json" --crf=16 --concurrency=2 --timeout=180000 *> out/logs/rv_encode.log
if ($LASTEXITCODE -ne 0) { Get-Content out/logs/rv_encode.log -Tail 15; throw "encode failed, see out/logs/rv_encode.log" }
Write-Host "wrote out/${Name}_blender.mp4"
if (-not $Keep) { Remove-Item -Recurse -Force $frames, "${frames}_tv" -ErrorAction SilentlyContinue; Write-Host "deleted the frames ($frames)" }
